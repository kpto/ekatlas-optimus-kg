"""Write the largest connected component of the graph.

A consumer that walks a path needs a graph whose nodes are reachable, not one
fragmented into thousands of small islands. This step reads the published graph
records, treats every edge as undirected, computes the connected components with
a union-find over the node keys, and writes the single largest component's nodes
and edges to `lcc_nodes.parquet` and `lcc_edges.parquet`. The component is a
reachability statement about the pinned releases, not a claim that the excluded
islands are wrong; the excluded records stay in the full graph.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import PurePosixPath

from ekatlas.distribution.model.public.artifacts import (
    graph_record_artifact,
)
from ekatlas.distribution.modules.runtime import (
    OutputStorage,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal.relations import RelationService
from ekatlas.distribution.service.internal.execution import (
    artifact_of,
    export_parquet,
    input_values,
    reference,
    relation_service,
)
from ekatlas.kernel import (
    ArtifactPattern,
    ArtifactType,
    DisruptedExecutionContext,
    ExecutionContext,
    Input,
    Instruction,
    InstructionKind,
    Key,
    Publication,
    Step,
    StepOutcome,
)

LCC_KIND = InstructionKind("largest_component", "duckdb")
RECORDS_INPUT = "records"

_MEMBERS = "_kg_lcc_members"


class LargestComponentPlanner:
    """Plan the one deferred step that writes the largest connected component."""

    component_id = "largest_component"
    version = "1"
    runtime_fields = ()

    def plan(self, model: object, context: object) -> Sequence[Step]:
        del model, context
        return (
            Step(
                component=self.component_id,
                name="write.largest_component",
                inputs=(
                    Input(
                        ArtifactPattern.of("core", "graph", "**"),
                        None,
                        RECORDS_INPUT,
                    ),
                ),
                outputs=(
                    Publication(
                        ArtifactType.of(self.component_id, "write_result"),
                        Key(("result",)),
                    ),
                ),
                instruction=Instruction(LCC_KIND, {}),
                assembly_preference="deferred",
            ),
        )


def _largest_members(
    edge_batches: Iterable[Sequence[tuple[str, str]]], nodes: list[str],
) -> list[str]:
    """The member keys of the connected component with the most nodes.

    Every edge is read as undirected. The keys share one union-find; the root
    with the largest node count is the component published. The edges arrive in
    batches and are folded in as they are read, so no full edge list is kept.
    """
    index: dict[str, int] = {}
    parent: list[int] = []

    def identifier(key: str) -> int:
        found = index.get(key)
        if found is None:
            found = len(parent)
            index[key] = found
            parent.append(found)
        return found

    def root(start: int) -> int:
        walk = start
        while parent[walk] != walk:
            parent[walk] = parent[parent[walk]]
            walk = parent[walk]
        return walk

    for node in nodes:
        identifier(node)
    for batch in edge_batches:
        for source, target in batch:
            left = root(identifier(source))
            right = root(identifier(target))
            if left != right:
                parent[left] = right

    counts: dict[int, int] = {}
    roots: list[int] = []
    for node in nodes:
        found = root(identifier(node))
        roots.append(found)
        counts[found] = counts.get(found, 0) + 1
    if not counts:
        return []
    largest = max(counts, key=lambda key: counts[key])
    return [
        node for node, found in zip(nodes, roots, strict=True)
        if found == largest
    ]


class LargestComponentExecutor:
    """Write the largest component's node and edge records to Parquet."""

    kinds = (LCC_KIND,)
    resources = (RelationService, OutputStorage)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        del instruction
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        resources = context.resources
        relations = relation_service(resources)
        storage = resources.get(OutputStorage)
        node_parts: list[str] = []
        edge_parts: list[str] = []
        for contribution in input_values(context, RECORDS_INPUT):
            artifact = artifact_of(contribution)
            if artifact is None:
                continue
            identity = graph_record_artifact(artifact.type)
            if identity is None:
                continue
            relation = reference(resources, artifact.value)
            part = (
                f"SELECT build_key FROM {relation}"
                if identity.kind == "node"
                else f"SELECT source_build_key, target_build_key FROM {relation}"
            )
            (node_parts if identity.kind == "node" else edge_parts).append(part)
        if not node_parts:
            return succeeded(context, {"largest_component": {}})
        nodes_sql = " UNION ALL BY NAME ".join(node_parts)
        edges_sql = (
            " UNION ALL BY NAME ".join(edge_parts) if edge_parts else
            "SELECT NULL AS source_build_key, NULL AS target_build_key WHERE FALSE"
        )
        nodes = [
            str(row[0])
            for row in relations.query(
                f"SELECT build_key FROM ({nodes_sql})"
            ).fetchall()
        ]
        cursor = relations.query(
            f"SELECT source_build_key, target_build_key FROM ({edges_sql})"
        )

        def batches() -> Iterable[list[tuple[str, str]]]:
            while batch := cursor.fetchmany(500_000):
                yield [
                    (str(source), str(target))
                    for source, target in batch
                    if source is not None and target is not None
                ]

        members = _largest_members(batches(), nodes)
        relations.materialize(
            _MEMBERS,
            "SELECT unnest(?::VARCHAR[]) AS key",
            [members],
        )
        written: dict[str, str] = {}
        node_destination = storage.child(PurePosixPath("lcc_nodes.parquet"))
        export_parquet(
            resources,
            f"SELECT n.build_key FROM ({nodes_sql}) n SEMI JOIN {_MEMBERS} m "
            "ON n.build_key = m.key",
            node_destination,
        )
        written["nodes"] = str(node_destination)
        edge_destination = storage.child(PurePosixPath("lcc_edges.parquet"))
        export_parquet(
            resources,
            f"SELECT e.* FROM ({edges_sql}) e "
            f"SEMI JOIN {_MEMBERS} s ON e.source_build_key = s.key "
            f"SEMI JOIN {_MEMBERS} t ON e.target_build_key = t.key",
            edge_destination,
        )
        written["edges"] = str(edge_destination)
        written["member_nodes"] = str(len(members))
        return succeeded(context, {"largest_component": written})


__all__ = ["LCC_KIND", "LargestComponentExecutor", "LargestComponentPlanner"]

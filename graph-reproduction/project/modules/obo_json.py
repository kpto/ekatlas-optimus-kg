"""Decode an OBO-graph JSON release into its declared term and relation tables.

An OBO-graph JSON document holds one graph object with a ``nodes`` array and an
``edges`` array. This adapter exposes two tables per document without reshaping
them: the term table carries each class's identifier and label (and the
``hasOBONamespace`` value a term states), and the relation table carries each
edge's subject, predicate and object. Filtering a predicate, resolving a
namespace or joining the two tables is a declared relation's job, not this
decoder's.
"""

from __future__ import annotations

from collections.abc import Sequence

from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import AssetTable, asset_tables
from ekatlas import GraphBlueprint
from ekatlas.kernel import (
    DisruptedExecutionContext,
    ExecutionContext,
    Instruction,
    InstructionKind,
    Output,
    PlanContext,
    Step,
    StepOutcome,
)

OBO_JSON_KIND = InstructionKind("source_relation", "obo_json")


def _quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _curie(column: str) -> str:
    return (
        f"replace(regexp_replace({column}, "
        f"'^http://purl.obolibrary.org/obo/', ''), '_', ':')"
    )


def _decode_sql(columns: frozenset[str], location: str) -> str:
    source = _quoted(location)
    if {"id", "label"} <= columns:
        subject = "json_extract_string(node, '$.id')"
        selected = [
            f"{_curie(subject)} AS id",
            "json_extract_string(node, '$.lbl') AS label",
        ]
        if "namespace" in columns:
            selected.append(
                "(SELECT basic_property.val "
                "FROM unnest(node.meta.basicPropertyValues) "
                "AS property(basic_property) "
                "WHERE basic_property.pred LIKE '%hasOBONamespace%' LIMIT 1) "
                "AS namespace"
            )
        if "xrefs" in columns:
            selected.append(
                "(list_transform(node.meta.xrefs, lambda x: x.val)) AS xrefs"
            )
        if "definition" in columns:
            selected.append(
                "(node.meta.definition.val) AS definition"
            )
        if "synonyms" in columns:
            selected.append(
                "(list_transform(node.meta.synonyms, lambda x: x.val)) AS synonyms"
            )
        for alias, predicate in (
            ("exact_synonyms", "hasExactSynonym"),
            ("related_synonyms", "hasRelatedSynonym"),
            ("narrow_synonyms", "hasNarrowSynonym"),
            ("broad_synonyms", "hasBroadSynonym"),
        ):
            if alias in columns:
                selected.append(
                    "(list_transform(list_filter(node.meta.synonyms, "
                    f"lambda x: x.pred = '{predicate}'), lambda x: x.val)) "
                    f"AS {alias}"
                )
        return (
            f"SELECT {', '.join(selected)} FROM ("
            "SELECT unnest(graphs[1].nodes) AS node "
            f"FROM read_json_auto({source}, maximum_object_size=536870912))"
        )
    edge_sub = "json_extract_string(edge, '$.sub')"
    edge_obj = "json_extract_string(edge, '$.obj')"
    return (
        "SELECT "
        f"{_curie(edge_sub)} AS sub, "
        "json_extract_string(edge, '$.pred') AS pred, "
        f"{_curie(edge_obj)} AS obj FROM ("
        "SELECT unnest(graphs[1].edges) AS edge "
        f"FROM read_json_auto({source}, maximum_object_size=536870912))"
    )


def _location(layout, table: AssetTable) -> str:
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member.lstrip('/')}"


class OboJsonPlanner:
    """Plan one decoded step per OBO-graph JSON relation the graph reads."""

    component_id = "obo_json"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.kind != "obo_json":
                continue
            columns = frozenset(column.name for column in table.columns)
            steps.append(Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(OBO_JSON_KIND, {
                    "relation": table.relation,
                    "sql": _decode_sql(columns, _location(layout, table)),
                }),
            ))
        return tuple(steps)


class OboJsonExecutor:
    """Decode one OBO-graph JSON table and return its reference."""

    kinds = (OBO_JSON_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        payload = instruction_payload(instruction)
        relations = context.resources.get(DuckDbService).relations
        relation = relations.view(str(payload["relation"]), str(payload["sql"]))
        return succeeded(context, relation)


__all__ = [
    "OBO_JSON_KIND",
    "OboJsonExecutor",
    "OboJsonPlanner",
]

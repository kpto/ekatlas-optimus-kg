"""Write the graph records to Parquet, the tabular form a columnar consumer reads.

The JSON Lines target serves a reader who diffs records; a Parquet target serves a
consumer that loads the graph into a columnar store and queries it (an analytics
or notebook consumer that scans node and edge tables). This step consumes the
published graph records for every node and edge kind, adds the record's `kind` and
`type`, and writes one flat table per record kind
(`graph_node_<label>.parquet`, `graph_edge_<family>.parquet`), so a consumer reads
one table per label rather than one heterogeneous file.
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import PurePosixPath

from ekatlas.distribution.model.public.artifacts import (
    CoreArtifactTypes,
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

PARQUET_KIND = InstructionKind("parquet_export", "duckdb")
RECORDS_INPUT = "records"


class ParquetPlanner:
    """Plan the one deferred step that writes the graph records to Parquet."""

    component_id = "parquet"
    version = "1"
    runtime_fields = ()

    def plan(self, model: object, context: object) -> Sequence[Step]:
        del model, context
        return (
            Step(
                component=self.component_id,
                name="write.parquet",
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
                instruction=Instruction(PARQUET_KIND, {}),
                assembly_preference="deferred",
            ),
        )


class ParquetExecutor:
    """Write the received node and edge records to two Parquet files."""

    kinds = (PARQUET_KIND,)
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
        storage = resources.get(OutputStorage)
        written: dict[str, str] = {}
        for contribution in input_values(context, RECORDS_INPUT):
            artifact = artifact_of(contribution)
            if artifact is None:
                continue
            identity = graph_record_artifact(artifact.type)
            if identity is None:
                continue
            relation = reference(resources, artifact.value)
            query = (
                f"SELECT *, '{identity.kind}' AS kind, "
                f"'{identity.component}' AS label FROM {relation}"
            )
            destination = storage.child(
                PurePosixPath(f"graph_{identity.kind}_{identity.component}.parquet")
            )
            export_parquet(resources, query, destination)
            written[f"{identity.kind}/{identity.component}"] = str(destination)
        return succeeded(context, {"parquet": written})


__all__ = ["PARQUET_KIND", "ParquetExecutor", "ParquetPlanner"]

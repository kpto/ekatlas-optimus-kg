"""The OnSIDES zip input adapter: one planner and one executor.

The zip archive holds the OnSIDES CSV members. This adapter decodes one declared
member per asset-backed relation: it extracts the member, reads it as text
columns as the source states them, and registers the relation the declarations
already name. It joins nothing, filters nothing and renames nothing.
"""

from __future__ import annotations

from collections.abc import Sequence
from zipfile import ZipFile

from ekatlas.distribution.interpreter.model.public import GraphBlueprint
from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    TemporaryStorage,
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import asset_tables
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

ONSIDES_ZIP_KIND = InstructionKind("source_relation", "onsides_zip")
ONSIDES_ZIP_FORMAT = "zip"


def _sql_string(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


class OnsidesZipPlanner:
    """Plan one no-input step per OnSIDES zip member the graph reads."""

    component_id = "onsides_zip"
    version = "1"
    runtime_fields = ()

    def plan(
        self, model: GraphBlueprint, context: PlanContext,
    ) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None:
                continue
            if (layout.format or layout.kind) != ONSIDES_ZIP_FORMAT:
                continue
            member = layout.members.get(table.relation_name)
            if member is None:
                continue
            steps.append(Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(ONSIDES_ZIP_KIND, {
                    "relation": table.relation,
                    "location": layout.locator,
                    "member": member,
                    "columns": [column.name for column in table.columns],
                }),
            ))
        return tuple(steps)


class OnsidesZipExecutor:
    """Extract one zip member and register its table as the declared relation."""

    kinds = (ONSIDES_ZIP_KIND,)
    resources = (DuckDbService, TemporaryStorage)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        payload = instruction_payload(instruction)
        relation_name = str(payload["relation"])
        location = str(payload["location"])
        member = str(payload["member"])
        declared = payload["columns"]
        if not isinstance(declared, (list, tuple)):
            raise ValueError(
                f"source instruction field 'columns' must be a sequence for "
                f"{relation_name!r}"
            )
        columns = [str(name) for name in declared]

        with ZipFile(location) as archive:
            data = archive.read(member)

        temporary = context.resources.get(TemporaryStorage).root
        csv_path = temporary / f"{relation_name}.csv"
        csv_path.write_bytes(data)

        relations = context.resources.get(DuckDbService).relations
        sql = (
            "SELECT * FROM read_csv_auto("
            f"{_sql_string(str(csv_path))}, all_varchar=true)"
        )
        present = {
            str(row[0]) for row in relations.query(f"DESCRIBE {sql}").fetchall()
        }
        missing = [name for name in columns if name not in present]
        if missing:
            raise RuntimeError(
                f"the zip member {member!r} at {location!r} for "
                f"{relation_name!r} is missing the declared field(s) "
                f"{', '.join(repr(name) for name in missing)}; it exposes "
                f"{', '.join(sorted(map(repr, present))) or 'no columns'}"
            )
        relation = relations.materialize(relation_name, sql)
        return succeeded(context, relation)


__all__ = [
    "ONSIDES_ZIP_FORMAT",
    "ONSIDES_ZIP_KIND",
    "OnsidesZipExecutor",
    "OnsidesZipPlanner",
]

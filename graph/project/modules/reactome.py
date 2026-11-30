"""Decode the headerless Reactome pathway and pathway-relation text files.

Reactome ships pathways as tab-separated ``stable id, name, species`` rows and
relations as tab-separated ``parent id, child id`` rows, neither with a header.
The bundled reader would treat the first data row as a header, so this adapter
supplies the column names the declarations already state. It decodes and casts
only; restricting a relation to human pathways or collapsing a row is a declared
relation's job.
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

REACTOME_KIND = InstructionKind("source_relation", "reactome")


def _quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _names(columns: frozenset[str]) -> tuple[str, ...]:
    if "parent_id" in columns:
        return ("parent_id", "child_id")
    return ("stable_id", "name", "species")


def _location(layout, table: AssetTable) -> str:
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member.lstrip('/')}"


class ReactomePlanner:
    """Plan one decoded step per Reactome text relation the graph reads."""

    component_id = "reactome"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.kind != "reactome":
                continue
            columns = frozenset(column.name for column in table.columns)
            names = "[" + ", ".join(
                _quoted(name) for name in _names(columns)
            ) + "]"
            sql = (
                "SELECT * FROM read_csv("
                f"{_quoted(_location(layout, table))}, header=false, delim='\t', "
                f"names={names})"
            )
            steps.append(Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(REACTOME_KIND, {
                    "relation": table.relation,
                    "sql": sql,
                }),
            ))
        return tuple(steps)


class ReactomeExecutor:
    """Decode one Reactome text table and return its reference."""

    kinds = (REACTOME_KIND,)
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
    "REACTOME_KIND",
    "ReactomeExecutor",
    "ReactomePlanner",
]

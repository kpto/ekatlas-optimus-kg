"""Decode the PrimeKG ``kg.csv`` edge list preserving its own grain and text ids.

PrimeKG emits one row per asserted edge across many relations, with a header and
quoted names that carry commas. The file is read with an explicit quote and
character escape and with every column typed as text, because the identifier
columns mix accession spaces (Entrez ids, DrugBank ids, MeSH ids) that an
inferred numeric type would corrupt. This adapter decodes; selecting a relation
and translating an identifier are declared relations' jobs.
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
from ekatlas.distribution.service.internal import asset_tables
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

PRIME_KG_KIND = InstructionKind("source_relation", "prime_kg")


def _quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _location(layout) -> str:
    member = next(iter(layout.members.values()), None)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member.lstrip('/')}"


class PrimeKgPlanner:
    """Plan one decoded step per PrimeKG relation the graph reads."""

    component_id = "prime_kg"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.kind != "prime_kg":
                continue
            location = _quoted(_location(layout))
            sql = (
                "SELECT * FROM read_csv("
                f"{location}, header=true, all_varchar=true, "
                "quote='\"', escape='\"')"
            )
            steps.append(Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(PRIME_KG_KIND, {
                    "relation": table.relation,
                    "sql": sql,
                }),
            ))
        return tuple(steps)


class PrimeKgExecutor:
    """Decode the PrimeKG edge list and return its reference."""

    kinds = (PRIME_KG_KIND,)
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
    "PRIME_KG_KIND",
    "PrimeKgExecutor",
    "PrimeKgPlanner",
]

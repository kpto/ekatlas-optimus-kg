"""Decode an OBO-graph JSON release into the term table a disease relation names.

An OBO-graph JSON document holds one graph object with a ``nodes`` array. This
adapter exposes that array without reshaping it: each row carries the class's
identifier, label, definition, the cross-references it states and whether the
release marks it deprecated. The identifier is the release's own local name (the
``MONDO_`` spelling), preserved so a consumer joins the platform identifier
unchanged. Selecting the classes of one ontology, filtering a cross-reference
namespace or joining a second table is a declared relation's job, not this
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

MONDO_JSON_KIND = InstructionKind("source_relation", "mondo_json")


def _quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _decode_sql(columns: frozenset[str], location: str) -> str:
    source = _quoted(location)
    subject = "json_extract_string(node, '$.id')"
    selected = [
        f"regexp_replace({subject}, '^http://purl.obolibrary.org/obo/', '') AS id",
        "json_extract_string(node, '$.lbl') AS name",
    ]
    if "definition" in columns:
        selected.append("(node.meta.definition.val) AS definition")
    if "xrefs" in columns:
        selected.append("(list_transform(node.meta.xrefs, lambda x: x.val)) AS xrefs")
    if "deprecated" in columns:
        selected.append("(node.meta.deprecated) AS deprecated")
    return (
        f"SELECT {', '.join(selected)} FROM ("
        "SELECT unnest(graphs[1].nodes) AS node "
        f"FROM read_json_auto({source}, maximum_object_size=536870912))"
    )


def _location(layout, table: AssetTable) -> str:
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member.lstrip('/')}"


class MondoPlanner:
    """Plan one decoded step per disease-ontology relation the graph reads."""

    component_id = "mondo_json"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.kind != "mondo_json":
                continue
            columns = frozenset(column.name for column in table.columns)
            steps.append(Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(MONDO_JSON_KIND, {
                    "relation": table.relation,
                    "sql": _decode_sql(columns, _location(layout, table)),
                }),
            ))
        return tuple(steps)


class MondoExecutor:
    """Decode one disease-ontology table and return its reference."""

    kinds = (MONDO_JSON_KIND,)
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
    "MONDO_JSON_KIND",
    "MondoExecutor",
    "MondoPlanner",
]

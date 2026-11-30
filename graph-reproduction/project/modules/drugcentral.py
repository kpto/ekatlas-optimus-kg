"""Decode the DrugCentral PostgreSQL dump's structures and identifier tables.

A PostgreSQL archive is line-oriented text with one ``COPY public.<table> ... FROM
stdin;`` block per table, tab-separated fields, ``\\N`` for an absent value and a
``\\.`` terminator. This adapter reads the archive once per table, splits each
``COPY`` row on the tab and publishes the columns the declaration names as the
source's own text; it does not join the identifier table to the structures table
or translate an id, which are declared relations' jobs.
"""

from __future__ import annotations

from collections.abc import Sequence

from ekatlas import GraphBlueprint
from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import AssetTable, asset_tables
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

DRUGCENTRAL_KIND = InstructionKind("source_relation", "drugcentral_dump")

# The COPY column order, as the archive states it.
_TABLE_COLUMNS: dict[str, tuple[str, ...]] = {
    "drugcentral_structures": (
        "cd_id", "cd_formula", "cd_molweight", "id", "clogp", "alogs",
        "cas_reg_no", "tpsa", "lipinski", "name", "no_formulations", "stem",
        "molfile", "mrdef", "enhanced_stereo", "arom_c", "sp3_c", "sp2_c",
        "sp_c", "halogen", "hetero_sp2_c", "rotb", "molimg", "o_n", "oh_nh",
        "inchi", "smiles", "rgb", "fda_labels", "inchikey", "status",
    ),
    "drugcentral_identifiers": (
        "id", "identifier", "id_type", "struct_id", "parent_match",
    ),
    "drugcentral_omop_relationships": (
        "id", "struct_id", "concept_id", "relationship_name", "concept_name",
        "umls_cui", "snomed_full_name", "cui_semantic_type",
        "snomed_conceptid",
    ),
}

# The PostgreSQL table each relation decodes.
_SQL_TABLE: dict[str, str] = {
    "drugcentral_structures": "structures",
    "drugcentral_identifiers": "identifier",
    "drugcentral_omop_relationships": "omop_relationship",
}

_SEPARATOR = chr(1)
_TERMINATOR = "\\."
_ABSENT = "\\N"


def _quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _location(layout, table: AssetTable) -> str:
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member.lstrip('/')}"


def _decode_sql(
    relation: str, declared: Sequence[str], location: str,
) -> str:
    order = _TABLE_COLUMNS[relation]
    sql_table = _SQL_TABLE[relation]
    fields = ", ".join(
        f'nullif((string_split(line, chr(9)))[{order.index(name) + 1}], '
        f"{_quoted(_ABSENT)}) AS \"{name}\""
        for name in declared
    )
    lines = (
        f"read_csv({_quoted(location)}, columns={{'line':'VARCHAR'}}, "
        f"delim='{_SEPARATOR}', header=false, quote='', escape='', "
        "ignore_errors=true)"
    )
    return (
        f"WITH l AS (SELECT row_number() OVER () AS n, line FROM {lines}), "
        f"b AS (SELECT min(n) AS s FROM l WHERE line LIKE "
        f"'COPY public.{sql_table} (%'), "
        f"e AS (SELECT min(n) AS e FROM l WHERE n > (SELECT s FROM b) "
        f"AND line = {_quoted(_TERMINATOR)}) "
        "SELECT " + fields + " FROM l, b, e "
        "WHERE l.n > b.s AND l.n < e.e"
    )


class DrugcentralPlanner:
    """Plan one decoded step per DrugCentral table the graph reads."""

    component_id = "drugcentral"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.kind != "drugcentral_dump":
                continue
            columns = tuple(column.name for column in table.columns)
            steps.append(Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(DRUGCENTRAL_KIND, {
                    "relation": table.relation,
                    "sql": _decode_sql(
                        table.relation_name, columns, _location(layout, table),
                    ),
                }),
            ))
        return tuple(steps)


class DrugcentralExecutor:
    """Decode one DrugCentral table and return its reference."""

    kinds = (DRUGCENTRAL_KIND,)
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
        relation = relations.materialize(
            str(payload["relation"]), str(payload["sql"]),
        )
        return succeeded(context, relation)


__all__ = [
    "DRUGCENTRAL_KIND",
    "DrugcentralExecutor",
    "DrugcentralPlanner",
]

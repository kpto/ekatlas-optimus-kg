"""The declared relation-space collapse: one edge per ordered endpoint pair.

OptimusKG's relation space asserts at most one edge per ordered endpoint pair and
label. Where several sources assert the same pair, the published relation is one
deterministic representative and the disagreement is retained as evidence, never
published as parallel edges. This module is that step, and this docstring is its
declaration: the priority table and the mutually-exclusive groups below are the
rule, passed into the plan so they are visible in ``ekatlas workflow``.

Priority (lowest wins; ties are broken alphabetically by the relation name) and
the mutually-exclusive groups are recovered from OptimusKG's pipeline, where they
were a coalesce and a flag rather than a stated premise:

- ``INDICATION`` 1, ``SYNERGISTIC_INTERACTION`` 1, every drug action type 1, the
  generic ``IS_A``/``INTERACTS_WITH``/``ASSOCIATED_WITH``/``LINKED_TO`` and the
  present/absent expression, phenotype and adverse-effect relations 1;
- ``CONTRAINDICATION`` 2, ``OFF_LABEL_USE`` 3;
- ``PARENT`` 10 and ``ENZYME`` 10, ``TRANSPORTER`` 11, ``CARRIER`` 12,
  ``TARGET`` 13;
- every other relation 100.

``relation_conflict`` is true when two or more members of one group are present:
``{INDICATION, CONTRAINDICATION, OFF_LABEL_USE}``,
``{PHENOTYPE_PRESENT, PHENOTYPE_ABSENT}``,
``{EXPRESSION_PRESENT, EXPRESSION_ABSENT}``,
``{AGONIST, ANTAGONIST, INVERSE_AGONIST}``, ``{ACTIVATOR, INHIBITOR}``,
``{POSITIVE_MODULATOR, NEGATIVE_MODULATOR}``,
``{POSITIVE_ALLOSTERIC_MODULATOR, NEGATIVE_ALLOSTERIC_MODULATOR}``.

The collapse keeps a pair that a source asserted under any relation; it only
chooses *which* relation represents the pair and flags genuine opposition, so it
does not adjudicate the disagreement. It is one pass over the edge records the
bindings produced; the fact that a representative must be chosen, and that the
choice is semantic, is the graph's stated limitation, not a hidden deduplication.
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
from ekatlas.kernel import (
    ArtifactPattern,
    DisruptedExecutionContext,
    ExecutionContext,
    Input,
    Instruction,
    InstructionKind,
    Key,
    Output,
    PlanContext,
    Step,
    StepOutcome,
    StepStatus,
)

RELATION_COLLAPSE_KIND = InstructionKind("relation_collapse", "duckdb")

RECORDS_INPUT = "records"
COLLAPSED_OUTPUT = "collapsed"

# The recovered priority table, lowest wins. A relation absent from this table
# is an unknown relation and takes the ``OTHER`` priority, so a stated relation
# always outweighs an unstated one.
RELATION_PRIORITY: tuple[tuple[str, int], ...] = (
    ("INDICATION", 1),
    ("SYNERGISTIC_INTERACTION", 1),
    ("AGONIST", 1),
    ("ANTAGONIST", 1),
    ("INVERSE_AGONIST", 1),
    ("INHIBITOR", 1),
    ("ACTIVATOR", 1),
    ("MODULATOR", 1),
    ("POSITIVE_MODULATOR", 1),
    ("NEGATIVE_MODULATOR", 1),
    ("POSITIVE_ALLOSTERIC_MODULATOR", 1),
    ("NEGATIVE_ALLOSTERIC_MODULATOR", 1),
    ("SUBSTRATE", 1),
    ("IS_A", 1),
    ("INTERACTS_WITH", 1),
    ("ASSOCIATED_WITH", 1),
    ("LINKED_TO", 1),
    ("EXPRESSION_PRESENT", 1),
    ("EXPRESSION_ABSENT", 1),
    ("PHENOTYPE_PRESENT", 1),
    ("PHENOTYPE_ABSENT", 1),
    ("ADVERSE_DRUG_REACTION", 1),
    ("CONTRAINDICATION", 2),
    ("OFF_LABEL_USE", 3),
    ("PARENT", 10),
    ("ENZYME", 10),
    ("TRANSPORTER", 11),
    ("CARRIER", 12),
    ("TARGET", 13),
    ("OTHER", 100),
)

# The recovered mutually-exclusive groups. A pair whose asserted relations fall
# in one group under two or more members is a conflict.
RELATION_CONFLICT_GROUPS: tuple[tuple[str, ...], ...] = (
    ("INDICATION", "CONTRAINDICATION", "OFF_LABEL_USE"),
    ("PHENOTYPE_PRESENT", "PHENOTYPE_ABSENT"),
    ("EXPRESSION_PRESENT", "EXPRESSION_ABSENT"),
    ("AGONIST", "ANTAGONIST", "INVERSE_AGONIST"),
    ("ACTIVATOR", "INHIBITOR"),
    ("POSITIVE_MODULATOR", "NEGATIVE_MODULATOR"),
    ("POSITIVE_ALLOSTERIC_MODULATOR", "NEGATIVE_ALLOSTERIC_MODULATOR"),
)

_PRIORITY_DEFAULT = 100


def _sql_text(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _relation_priority_case() -> str:
    branches = " ".join(
        f"WHEN {_sql_text(relation)} THEN {priority}"
        for relation, priority in RELATION_PRIORITY
    )
    return f'CASE "relation" {branches} ELSE {_PRIORITY_DEFAULT} END'


def _conflict_expression() -> str:
    parts = []
    for group in RELATION_CONFLICT_GROUPS:
        members = ", ".join(_sql_text(member) for member in group)
        parts.append(
            "array_length(list_filter("
            'list_distinct(list("relation")), '
            f"lambda r: r IN ({members}))) >= 2"
        )
    return "(" + " OR ".join(parts) + ")"


def collapse_sql(source: str, carry: Sequence[str] = ()) -> str:
    """The one-row-per-pair projection over one edge family's records.

    The representative relation is the lowest-priority asserted relation, ties
    broken alphabetically; ``sources`` is the union of the contributing source
    names; ``relation_assertions`` is every ``source|relation`` statement kept;
    ``relation_conflict`` is the mutually-exclusive group test. ``carry`` names
    the edge's other declared properties; each is folded with a deterministic
    minimum so the pair keeps one representative evidence value.
    """
    representative = (
        "arg_min(\"relation\", "
        f"lpad(CAST({_relation_priority_case()} AS VARCHAR), 3, '0') "
        '|| "relation")'
    )
    assertions = (
        "list_sort(list_distinct(flatten(list("
        "list_transform(\"sources\", "
        "lambda s: s || '|' || \"relation\")))))"
    )
    carried = "".join(
        f', min("{_quote(name)}") AS "{_quote(name)}"' for name in carry
    )
    return (
        'SELECT "source_build_key", "target_build_key", '
        'min("build_key") AS "build_key", '
        f'{representative} AS "relation", '
        'list_sort(list_distinct(flatten(list("sources")))) AS "sources", '
        f'{assertions} AS "relation_assertions", '
        f'{_conflict_expression()} AS "relation_conflict"'
        f'{carried} '
        f'FROM {source} '
        'GROUP BY "source_build_key", "target_build_key"'
    )


def _quote(name: str) -> str:
    return name.replace('"', '""')


_COMPUTED_PROPERTIES = frozenset(
    {"relation", "sources", "relation_assertions", "relation_conflict"}
)


def _bound_edges(
    blueprint: GraphBlueprint,
) -> tuple[tuple[str, tuple[str, ...]], ...]:
    bound = {binding.component for binding in blueprint.bindings}
    return tuple(
        (
            edge.name,
            tuple(
                prop.name
                for prop in edge.properties
                if prop.name not in _COMPUTED_PROPERTIES
            ),
        )
        for edge in blueprint.graph.edges
        if edge.name in bound
    )


class RelationCollapsePlanner:
    """Plan one collapse step per bound edge family."""

    component_id = "relation_collapse"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for name, carry in _bound_edges(model):
            records_type = CoreArtifactTypes.graph_records("edge", name)
            steps.append(Step(
                component=self.component_id,
                name=f"collapse.{name}",
                inputs=(
                    Input(
                        type=ArtifactPattern(records_type.key),
                        opening_name=None,
                        declared_name=RECORDS_INPUT,
                    ),
                ),
                outputs=(
                    Output(records_type, opening_name=Key((COLLAPSED_OUTPUT,))),
                ),
                instruction=Instruction(
                    RELATION_COLLAPSE_KIND,
                    {
                        "relation": f"kg_collapse_{name}",
                        "priority": dict(RELATION_PRIORITY),
                        "conflicts": [list(group) for group in RELATION_CONFLICT_GROUPS],
                        "carry": list(carry),
                    },
                ),
            ))
        return tuple(steps)


def _first_relation(context: ExecutionContext) -> object | None:
    for contributions in context.inputs.values():
        for item in contributions:
            if item.artifact is not None:
                return item.artifact.value
    return None


class RelationCollapseExecutor:
    """Collapse one edge family's records to one row per ordered pair."""

    kinds = (RELATION_COLLAPSE_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        payload = instruction_payload(instruction)
        relation_name = str(payload["relation"])
        raw_carry = payload.get("carry")
        carry = (
            tuple(str(name) for name in raw_carry)
            if isinstance(raw_carry, list)
            else ()
        )
        relations = context.resources.get(DuckDbService).relations
        input_relation = _first_relation(context)
        if input_relation is None:
            return StepOutcome(context.step_id, StepStatus.SUCCEEDED)
        source = relations.reference(input_relation)
        relation = relations.materialize(
            relation_name, collapse_sql(source, carry),
        )
        return succeeded(context, relation)


__all__ = [
    "COLLAPSED_OUTPUT",
    "RELATION_COLLAPSE_KIND",
    "RELATION_CONFLICT_GROUPS",
    "RELATION_PRIORITY",
    "RelationCollapseExecutor",
    "RelationCollapsePlanner",
    "collapse_sql",
]

"""A project relation operation: one mechanism per drug-gene pair.

Several Open Targets mechanism rows may pair the same drug with the same gene
under different action types. This operation groups the pairs and keeps the
lexicographically smallest action type, so a DRG-GEN edge has one deterministic
representative instead of parallel rows.
"""

from __future__ import annotations

from collections.abc import Sequence

from ekatlas import (
    Array,
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class MechanismPair(Shape):
    drug_id: Selection[str]
    gene_id: Selection[str]
    relation: Selection[str]
    relation_assertions: Selection[Array[str]]
    relation_conflict: Selection[bool]


COLLAPSE_MECHANISMS = RelationOperationSpec(
    name="collapse_mechanisms",
    output=MechanismPair,
    grain="one_per_group",
)
collapse_mechanisms = RelationOperation(COLLAPSE_MECHANISMS)


class CollapseMechanismsEmitter:
    """Emit one row per drug-gene pair with its smallest action type."""

    node_type = RowOperationDTO

    def emit(
        self,
        plan: RowOperationDTO,
        context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return (
            'SELECT "drug_id", "gene_id", '
            'min("relation") AS "relation", '
            'array_agg(DISTINCT "relation") AS "relation_assertions", '
            'count(DISTINCT "relation") > 1 AS "relation_conflict" '
            f'FROM {relation} GROUP BY "drug_id", "gene_id"'
        )


__all__ = [
    "COLLAPSE_MECHANISMS",
    "CollapseMechanismsEmitter",
    "MechanismPair",
    "collapse_mechanisms",
]

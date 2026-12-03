"""Aggregate one DrugCentral concept's stated attributes per canonical node id.

The archive states, for each clinical relationship, a UMLS concept with its
concept number and name, a SNOMED concept identifier and fully specified name,
and the UMLS semantic type. One canonical node may be reached by several
relationships, so this relation collapses them to one row per node id: the
concept numbers, concept names, SNOMED identifiers and SNOMED names become
sorted distinct lists, and the UMLS concept identifier and semantic type become
the smallest stated value. It is a grain change, so it is a project relation
operation; the decoder and the crosswalk join stay elsewhere.
"""

from __future__ import annotations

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
from ekatlas.distribution.modules.duckdb import RowSourceEmissionContext


class ConceptAttributes(Shape):
    node_id: Selection[str]
    umls_cui: Selection[str | None]
    concept_ids: Selection[Array[str]]
    concept_names: Selection[Array[str]]
    snomed_full_names: Selection[Array[str]]
    cui_semantic_type: Selection[str | None]
    snomed_concept_ids: Selection[Array[str]]


AGGREGATE_CONCEPT_ATTRIBUTES: RelationOperationSpec[Shape, ConceptAttributes] = (
    RelationOperationSpec(
        name="aggregate_concept_attributes",
        output=ConceptAttributes,
        grain="one_per_group",
    )
)

aggregate_concept_attributes: RelationOperation[Shape, ConceptAttributes] = (
    RelationOperation(AGGREGATE_CONCEPT_ATTRIBUTES)
)


def _quote(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def _distinct_list(column: str) -> str:
    return (
        f"list_sort(list_distinct(list_filter(list({_quote(column)}), "
        "lambda item: item IS NOT NULL)))"
    )


def _smallest(column: str) -> str:
    return f"min({_quote(column)})"


class AggregateConceptAttributesEmitter:
    """Emit one row per node id with the archive's concept attributes."""

    node_type = RowOperationDTO

    def emit(
        self,
        plan: RowOperationDTO,
        context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        columns = ", ".join((
            _quote("node_id"),
            f'{_smallest("umls_cui")} AS {_quote("umls_cui")}',
            f'{_distinct_list("concept_id")} AS {_quote("concept_ids")}',
            f'{_distinct_list("concept_name")} AS {_quote("concept_names")}',
            f'{_distinct_list("snomed_full_name")} AS {_quote("snomed_full_names")}',
            f'{_smallest("cui_semantic_type")} AS {_quote("cui_semantic_type")}',
            f'{_distinct_list("snomed_concept_id")} AS {_quote("snomed_concept_ids")}',
        ))
        return (
            f"SELECT {columns} FROM {relation} "
            f"GROUP BY {_quote('node_id')}"
        )


__all__ = [
    "AGGREGATE_CONCEPT_ATTRIBUTES",
    "AggregateConceptAttributesEmitter",
    "ConceptAttributes",
    "aggregate_concept_attributes",
]

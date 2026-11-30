"""Expand each HPO term's cross-references to one row per reference."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.hp_terms import HpTerms

terms = HpTerms.row_source()


class HpoCrossReferences(Stage(terms)):
    options = StageOptions(
        name="hpo_cross_references",
        definition=Definition(
            grain="one row per HPO term and cross-reference",
            identity=("hp_id", "xref"),
        ),
    )

    hp_id = computed_field(terms.shape.id, meaning=Omitted)
    xref = computed_field(
        terms.shape.xrefs.alter_rows().expand(), meaning=Omitted
    )

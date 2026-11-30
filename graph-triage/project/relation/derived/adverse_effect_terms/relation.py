"""The published adverse-effect term relation."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.source.onsides_adverse_effects import OnsidesAdverseEffects
from project.relation.source.onsides_terms import OnsidesTerms


reactions = OnsidesAdverseEffects.row_source()
terms = OnsidesTerms.row_source()


joined = reactions.join(
    terms,
    on=lambda reaction, term: (reaction.effect_meddra_id, term.meddra_id),
    how="left",
)
rows = joined.distinct()


class AdverseEffectTerms(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="adverse_effect_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per adverse-effect term the reaction list names",
                identity=("effect_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the distinct adverse-effect terms the drug reactions name, "
                    "with the term label MedDRA supplies.",
                    limitations=(
                        Limitation(
                            "A term the MedDRA vocabulary does not name is kept by "
                            "identifier with an absent label."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one adverse-effect term named by at least one drug "
                        "reaction."
                    ),
                ),
            ),
        ),
    )

    effect_id = computed_field(
        rows.shape.left.extract(lambda reaction: reaction.effect_meddra_id),
        definition=FieldDefinition("The MedDRA adverse-effect identifier stated."),
        meaning=Omitted,
    )
    effect_name = computed_field(
        rows.shape.right.extract(lambda term: term.meddra_name),
        definition=FieldDefinition(
            "The term name MedDRA states, absent when it names none."
        ),
        meaning=Omitted,
    )

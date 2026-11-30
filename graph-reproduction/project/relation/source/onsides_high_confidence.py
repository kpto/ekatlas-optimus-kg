"""The OnSIDES high-confidence ingredient-adverse-effect source relation."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.onsides import Onsides


class OnsidesHighConfidence(SourceRelation[Onsides]):
    options = SourceRelationOptions(
        name="onsides_high_confidence",
        contract=Contract(
            definition=Definition(
                grain="one row per ingredient and adverse effect",
                identity=("ingredient_id", "effect_meddra_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the ingredient-to-adverse-effect pairs the "
                    "drug-phenotype connection reads.",
                    limitations=(
                        Limitation(
                            "The relation states a label association, not an "
                            "observed adverse event rate."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row pairs one RxNorm ingredient with one MedDRA "
                          "adverse effect."),
                ),
            ),
        ),
    )

    ingredient_id: Field[str] = field(
        definition=FieldDefinition("The RxNorm ingredient identifier."),
        meaning=Omitted,
    )
    effect_meddra_id: Field[str] = field(
        definition=FieldDefinition("The MedDRA adverse-effect identifier."),
        meaning=Omitted,
    )

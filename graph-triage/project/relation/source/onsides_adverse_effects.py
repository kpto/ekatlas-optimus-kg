"""The OnSIDES high-confidence adverse-effect source relation."""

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


class OnsidesAdverseEffects(SourceRelation[Onsides]):
    options = SourceRelationOptions(
        name="onsides_adverse_effects",
        contract=Contract(
            definition=Definition(
                grain="one row per drug-ingredient and adverse-effect pair",
                identity=("ingredient_id", "effect_meddra_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the adverse reactions a drug ingredient is reported to "
                    "cause.",
                    limitations=(
                        Limitation(
                            "A row is a label-derived signal, not an observed "
                            "incidence."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row pairs one RxNorm ingredient with one MedDRA "
                        "adverse-effect identifier."
                    ),
                ),
            ),
        ),
    )

    ingredient_id: Field[str] = field(
        name="ingredient_id",
        definition=FieldDefinition("The RxNorm ingredient identifier OnSIDES states."),
        meaning=Omitted,
    )
    effect_meddra_id: Field[str] = field(
        name="effect_meddra_id",
        definition=FieldDefinition("The MedDRA adverse-effect identifier stated."),
        meaning=Omitted,
    )

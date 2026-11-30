"""The OnSIDES RxNorm-implement source relation."""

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


class OnsidesIngredients(SourceRelation[Onsides]):
    options = SourceRelationOptions(
        name="onsides_ingredients",
        contract=Contract(
            definition=Definition(
                grain="one row per RxNorm ingredient",
                identity=("rxnorm_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Name the drug ingredients a reported adverse reaction is "
                    "keyed by.",
                    limitations=(
                        Limitation(
                            "It is the RxNorm ingredient register OnSIDES ships, not "
                            "a crosswalk to ChEMBL."
                        ),
                    ),
                ),
                claims=(Claim("One row is one RxNorm ingredient."),),
            ),
        ),
    )

    rxnorm_id: Field[str] = field(
        name="rxnorm_id",
        definition=FieldDefinition("The RxNorm ingredient identifier."),
        meaning=Omitted,
    )
    rxnorm_name: Field[str] = field(
        name="rxnorm_name",
        definition=FieldDefinition("The ingredient name RxNorm states."),
        meaning=Omitted,
    )

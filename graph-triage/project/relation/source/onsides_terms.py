"""The OnSIDES MedDRA-term source relation."""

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


class OnsidesTerms(SourceRelation[Onsides]):
    options = SourceRelationOptions(
        name="onsides_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per MedDRA adverse-effect term",
                identity=("meddra_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Name the adverse-effect terms a reported reaction is keyed by.",
                    limitations=(
                        Limitation(
                            "MedDRA terms remain separate records from HPO terms; "
                            "they are not merged by meaning."
                        ),
                    ),
                ),
                claims=(Claim("One row is one MedDRA adverse-effect term."),),
            ),
        ),
    )

    meddra_id: Field[str] = field(
        name="meddra_id",
        definition=FieldDefinition("The MedDRA term identifier."),
        meaning=Omitted,
    )
    meddra_name: Field[str] = field(
        name="meddra_name",
        definition=FieldDefinition("The adverse-effect term name MedDRA states."),
        meaning=Omitted,
    )

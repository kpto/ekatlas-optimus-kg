"""The MedDRA adverse-effect vocabulary source relation."""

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


class OnsidesMeddraTerms(SourceRelation[Onsides]):
    options = SourceRelationOptions(
        name="onsides_meddra_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per MedDRA term",
                identity=("meddra_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the MedDRA term names the phenotype record reads.",
                    limitations=(
                        Limitation(
                            "It is a vocabulary extract, not the full MedDRA "
                            "hierarchy."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one MedDRA term and its term type."),
                ),
            ),
        ),
    )

    meddra_id: Field[str] = field(
        definition=FieldDefinition("The MedDRA identifier."),
        meaning=Omitted,
    )
    meddra_name: Field[str] = field(
        definition=FieldDefinition("The MedDRA term name."),
        meaning=Omitted,
    )
    meddra_term_type: Field[str] = field(
        definition=FieldDefinition("The MedDRA term type (PT or LLT)."),
        meaning=Omitted,
    )

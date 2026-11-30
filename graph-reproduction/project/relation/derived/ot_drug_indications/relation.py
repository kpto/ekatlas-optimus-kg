"""One row per Open Targets molecule and indication."""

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

from project.relation.source.ot_drug_indications import OpenTargetsIndications

molecules = OpenTargetsIndications.row_source()


class OpenTargetsDrugIndications(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="ot_drug_indication_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule and indication",
                identity=("drug_id", "indication"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the indications each molecule states as their own rows, "
                    "for the drug-disease connection.",
                    limitations=(
                        Limitation(
                            "An indication is a source assertion about a use, not "
                            "an approved label."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one indication of one molecule."),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        molecules.shape.id,
        definition=FieldDefinition("The ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    indication = computed_field(
        molecules.shape.indications.alter_rows().expand(),
        definition=FieldDefinition("One indication the molecule states."),
        meaning=Omitted,
    )

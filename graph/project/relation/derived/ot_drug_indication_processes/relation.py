"""One row per molecule and indication whose target is a Gene Ontology term."""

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

from project.relation.derived.ot_drug_indication_processes._rows import (
    DrugIndicationRows,
)

rows = DrugIndicationRows.row_source().where(
    lambda row: row.indications.extract(lambda indication: indication.disease)
    .alter_rows().drop_null().before_separator("_").equals("GO")
)


class OpenTargetsDrugProcesses(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_drug_indication_processes",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule and process indication",
                identity=("drug_id", "indication"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the indications whose target is a physiological process "
                    "rather than a disease, for the drug-process connection.",
                    limitations=(
                        Limitation(
                            "The process identifier is stated by the platform in "
                            "its own GO spelling and is translated downstream."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one process indication of one molecule."),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.drug_id,
        definition=FieldDefinition("The ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    indication = computed_field(
        rows.shape.indications,
        definition=FieldDefinition("One process indication the molecule states."),
        meaning=Omitted,
    )

"""One row per Open Targets molecule and indication whose target is a disease."""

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

from project.relation.derived.ot_drug_indications.relation import (
    OpenTargetsDrugIndications,
)

indications = OpenTargetsDrugIndications.row_source()

# The platform states phenotype and process concepts in the same indication table
# under their own namespaces; this relation is the disease partition, so those two
# namespaces are excluded here and read by the drug-phenotype and drug-process
# connections.
rows = indications.where(
    lambda row: row.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        row.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
)


class OpenTargetsDrugDiseaseIndications(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_drug_disease_indications",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule and disease-targeted indication",
                identity=("drug_id", "indication"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the indications whose target is a disease concept rather "
                    "than a phenotype or process concept, for the drug-disease "
                    "connection.",
                    limitations=(
                        Limitation(
                            "The platform states the phenotype and process targets "
                            "in the same table; those rows are read by the "
                            "drug-phenotype and drug-process connections."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "An indication whose disease identifier is outside the "
                        "phenotype and process namespaces is a drug-disease "
                        "assertion."
                    ),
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
        rows.shape.indication,
        definition=FieldDefinition("One indication the molecule states."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id,
        definition=FieldDefinition("The disease identifier indicated."),
        meaning=Omitted,
    )
    max_phase = computed_field(
        rows.shape.max_phase,
        definition=FieldDefinition(
            "The highest clinical trial phase the indication states."
        ),
        meaning=Omitted,
    )
    reference_ids = computed_field(
        rows.shape.reference_ids,
        definition=FieldDefinition(
            "The evidence identifiers the indication's references state, without "
            "repetition."
        ),
        meaning=Omitted,
    )

"""Read each HPO-targeted indication under the phenotype identifier."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field

from project.relation.derived.ot_drug_indications.relation import (
    OpenTargetsDrugIndications,
)

indications = OpenTargetsDrugIndications.row_source()

rows = indications.where(
    lambda row: row.disease_id.alter_rows()
    .drop_null()
    .before_separator("_")
    .equals("HP")
)


class PhenotypeIndicationRows(Stage(rows)):
    options = StageOptions(
        name="ot_phenotype_indication_rows",
        definition=Definition(
            grain="one row per molecule and HPO-targeted indication",
            identity=("drug_id", "phenotype_id"),
        ),
    )

    drug_id = computed_field(rows.shape.drug_id, meaning=Omitted)
    phenotype_id = computed_field(
        rows.shape.disease_id.alter_rows().drop_null().replace("_", ":"),
        meaning=Omitted,
    )
    reference_ids = computed_field(rows.shape.reference_ids, meaning=Omitted)
    max_phase = computed_field(rows.shape.max_phase, meaning=Omitted)

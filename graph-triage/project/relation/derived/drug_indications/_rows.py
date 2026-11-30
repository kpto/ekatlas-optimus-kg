"""Expand each drug molecule to one row per nested indication."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field

from project.relation.source.open_targets_indications import OpenTargetsIndications


molecules = OpenTargetsIndications.row_source()


class IndicationRows(Stage(molecules)):
    options = StageOptions(
        name="indication_rows",
        definition=Definition(
            grain="one row per drug and disease Open Targets asserts",
            identity=("drug_id", "disease_id"),
        ),
    )

    drug_id = computed_field(
        molecules.shape.id.alter_rows().drop_null(), meaning=Omitted
    )
    disease_id = computed_field(
        molecules.shape.indications.alter_rows()
        .expand()
        .extract(lambda indication: indication.disease)
        .alter_rows()
        .drop_null(),
        meaning=Omitted,
    )
    disease_name = computed_field(
        molecules.shape.indications.alter_rows()
        .expand()
        .extract(lambda indication: indication.efo_name),
        meaning=Omitted,
    )

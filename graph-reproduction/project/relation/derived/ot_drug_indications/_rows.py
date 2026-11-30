"""Expand each molecule's indications to one row per indication."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field

from project.relation.source.ot_drug_indications import OpenTargetsIndications

molecules = OpenTargetsIndications.row_source()


class IndicationExpandedRows(Stage(molecules)):
    options = StageOptions(
        name="ot_indication_expanded_rows",
        definition=Definition(
            grain="one row per molecule and indication",
            identity=("drug_id", "indication"),
        ),
    )

    drug_id = computed_field(molecules.shape.id, meaning=Omitted)
    indication = computed_field(
        molecules.shape.indications.alter_rows().expand(), meaning=Omitted
    )

"""Expand each molecule's indications to one row per indication."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.ot_drug_indications import OpenTargetsIndications

molecules = OpenTargetsIndications.row_source()


class DrugIndicationRows(Stage(molecules)):
    options = StageOptions(
        name="drug_indication_rows",
        definition=Definition(
            grain="one row per molecule indication",
            identity=("drug_id", "indications"),
        ),
    )

    drug_id = computed_field(molecules.shape.id, meaning=Omitted)
    indications = computed_field(
        molecules.shape.indications.alter_rows().expand(), meaning=Omitted
    )

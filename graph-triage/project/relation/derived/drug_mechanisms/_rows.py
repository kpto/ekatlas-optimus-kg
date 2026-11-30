"""Expand each mechanism to one row per acting drug and acted-on target."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field

from project.relation.source.open_targets_mechanisms import OpenTargetsMechanisms


mechanisms = OpenTargetsMechanisms.row_source()


class MechanismRows(Stage(mechanisms)):
    options = StageOptions(
        name="mechanism_rows",
        definition=Definition(
            grain="one row per drug and gene a mechanism of action pairs",
            identity=("drug_id", "gene_id", "relation"),
        ),
    )

    drug_id = computed_field(
        mechanisms.shape.chembl_ids.alter_rows().expand(),
        meaning=Omitted,
    )
    gene_id = computed_field(
        mechanisms.shape.targets.alter_rows().expand(),
        meaning=Omitted,
    )
    relation = computed_field(
        mechanisms.shape.action_type.alter_rows().drop_null(), meaning=Omitted
    )

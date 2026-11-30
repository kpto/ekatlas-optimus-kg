"""Expand a mechanism row to one drug and one target per row."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.ot_drug_mechanisms import OpenTargetsMechanisms

mechanisms = OpenTargetsMechanisms.row_source()


class MechanismDrugs(Stage(mechanisms)):
    options = StageOptions(
        name="mechanism_drugs",
        definition=Definition(
            grain="one row per mechanism and drug",
            identity=("chembl_ids", "action_type", "targets"),
        ),
    )

    action_type = computed_field(mechanisms.shape.action_type, meaning=Omitted)
    mechanism_of_action = computed_field(
        mechanisms.shape.mechanism_of_action, meaning=Omitted
    )
    chembl_ids = computed_field(
        mechanisms.shape.chembl_ids.alter_rows().expand(), meaning=Omitted
    )
    target_name = computed_field(mechanisms.shape.target_name, meaning=Omitted)
    targets = computed_field(mechanisms.shape.targets, meaning=Omitted)
    references = computed_field(mechanisms.shape.references, meaning=Omitted)


class MechanismTargets(Stage(MechanismDrugs.row_source())):
    options = StageOptions(
        name="mechanism_targets",
        definition=Definition(
            grain="one row per drug and target",
            identity=("drug_id", "gene_id", "action_type"),
        ),
    )

    action_type = computed_field(
        MechanismDrugs.action_type, meaning=Omitted
    )
    drug_id = computed_field(MechanismDrugs.chembl_ids, meaning=Omitted)
    gene_id = computed_field(
        MechanismDrugs.targets.alter_rows().expand(), meaning=Omitted
    )
    mechanism_of_action = computed_field(
        MechanismDrugs.mechanism_of_action, meaning=Omitted
    )
    references = computed_field(MechanismDrugs.references, meaning=Omitted)


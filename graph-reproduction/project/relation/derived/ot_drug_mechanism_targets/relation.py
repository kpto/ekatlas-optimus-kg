"""One row per drug, target and asserted action type."""

from ekatlas import (
    Array,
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

from project.expression.flatten_items import flatten_items
from project.relation.derived.ot_drug_mechanism_targets._rows import (
    MechanismTargets,
)

rows = MechanismTargets.row_source().where(
    lambda row: row.action_type.alter_rows().drop_null().equals("INHIBITOR")
    .or_(row.action_type.alter_rows().drop_null().equals("ANTAGONIST"))
    .or_(row.action_type.alter_rows().drop_null().equals("AGONIST"))
    .or_(row.action_type.alter_rows().drop_null().equals("MODULATOR"))
    .or_(row.action_type.alter_rows().drop_null().equals("ACTIVATOR"))
    .or_(row.action_type.alter_rows().drop_null().equals("SUBSTRATE"))
)


class OpenTargetsDrugMechanismTargets(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_drug_mechanism_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per drug, target and action type",
                identity=("drug_id", "gene_id", "action_type"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each drug-target mechanism assertion as a drug-gene "
                    "row, keeping only the action types the drug-gene connection "
                    "names.",
                    limitations=(
                        Limitation(
                            "The row states a mechanism a source asserts, not a "
                            "measured potency or selectivity."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row pairs one drug with one target under one action "
                          "type."),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.drug_id,
        definition=FieldDefinition("The ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    gene_id = computed_field(
        rows.shape.gene_id,
        definition=FieldDefinition("The Ensembl target identifier."),
        meaning=Omitted,
    )
    action_type = computed_field(
        rows.shape.action_type,
        definition=FieldDefinition("The action type the source states."),
        meaning=Omitted,
    )
    mechanism_of_action = computed_field(
        rows.shape.mechanism_of_action,
        definition=FieldDefinition("The mechanism description the source states."),
        meaning=Omitted,
    )
    source_ids = computed_field(
        rows.shape.references.alter_rows()
        .drop_null()
        .transform_items(lambda reference: reference.extract(lambda item: item.ids))
        .custom_op(flatten_items)
        .unique()
        .sort(),
        definition=FieldDefinition(
            "The evidence identifiers the mechanism's references state, without "
            "repetition."
        ),
        meaning=Omitted,
    )
    source_urls = computed_field(
        rows.shape.references.alter_rows()
        .drop_null()
        .transform_items(lambda reference: reference.extract(lambda item: item.urls))
        .custom_op(flatten_items)
        .unique()
        .sort(),
        definition=FieldDefinition(
            "The evidence URLs the mechanism's references state, without repetition."
        ),
        meaning=Omitted,
    )


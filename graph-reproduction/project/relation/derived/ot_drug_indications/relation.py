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

from project.expression.flatten_items import flatten_items
from project.relation.derived.ot_drug_indications._rows import (
    IndicationExpandedRows,
)

rows = IndicationExpandedRows.row_source()


class OpenTargetsDrugIndications(DerivedRelation(rows)):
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
        rows.shape.indication.extract(lambda value: value.disease),
        definition=FieldDefinition("The disease or process identifier indicated."),
        meaning=Omitted,
    )
    max_phase = computed_field(
        rows.shape.indication.extract(lambda value: value.max_phase),
        definition=FieldDefinition(
            "The highest clinical trial phase the indication states."
        ),
        meaning=Omitted,
    )
    reference_ids = computed_field(
        rows.shape.indication.extract(lambda value: value.references)
        .alter_rows()
        .drop_null()
        .transform_items(lambda reference: reference.extract(lambda item: item.ids))
        .custom_op(flatten_items)
        .unique()
        .sort(),
        definition=FieldDefinition(
            "The evidence identifiers the indication's references state, without "
            "repetition."
        ),
        meaning=Omitted,
    )

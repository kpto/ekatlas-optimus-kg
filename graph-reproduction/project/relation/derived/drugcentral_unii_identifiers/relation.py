"""Publish each ChEMBL-keyed structure's FDA Unique Ingredient Identifier."""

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

from project.relation.derived.drugcentral_attributes.relation import (
    DrugcentralAttributes,
)
from project.relation.source.drugcentral_identifiers import DrugcentralIdentifiers

attributes = DrugcentralAttributes.row_source()
identifiers = DrugcentralIdentifiers.row_source().where(
    lambda row: row.id_type.alter_rows().drop_null().equals("UNII")
)

rows = attributes.join(
    identifiers,
    on=lambda attribute, identifier: (
        attribute.struct_id,
        identifier.struct_id,
    ),
    how="inner",
)


class DrugcentralUniiIdentifiers(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="drugcentral_unii_identifiers",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and stated UNII",
                identity=("drug_id", "unique_ingredient_identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each structure's FDA Unique Ingredient Identifier under "
                    "the ChEMBL identifier the drug record is keyed by, so a "
                    "consumer can recognise the ingredient the source states.",
                    limitations=(
                        Limitation(
                            "Only a structure that states both a ChEMBL identifier "
                            "and a UNII namespace supplies a value; a structure "
                            "without either keeps no UNII here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row pairs one ChEMBL-keyed structure with the UNII the "
                        "identifier table states for it."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.left.extract(lambda attribute: attribute.drug_id),
        definition=FieldDefinition("The ChEMBL identifier."),
        meaning=Omitted,
    )
    unique_ingredient_identifier = computed_field(
        rows.shape.right.extract(lambda identifier: identifier.identifier),
        definition=FieldDefinition(
            "The FDA Unique Ingredient Identifier stated."
        ),
        meaning=Omitted,
    )

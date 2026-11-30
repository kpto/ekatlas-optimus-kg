"""Publish the DrugCentral external identifiers of each ChEMBL-keyed drug."""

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
identifiers = DrugcentralIdentifiers.row_source()

rows = attributes.join(
    identifiers,
    on=lambda a, i: (a.struct_id, i.struct_id),
    how="inner",
)


class DrugcentralJointIdentifiers(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="drugcentral_joint_identifiers",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and external identifier",
                identity=("drug_id", "id_type", "identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the external identifiers each drug's structure states, so "
                    "the drug record carries the accessions and namespaces it is "
                    "known by.",
                    limitations=(
                        Limitation(
                            "A structure the archive states no identifier for "
                            "supplies no row here."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row states one external identifier of one drug."),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.left.extract(lambda a: a.drug_id),
        definition=FieldDefinition("The ChEMBL identifier."),
        meaning=Omitted,
    )
    id_type = computed_field(
        rows.shape.right.extract(lambda i: i.id_type),
        definition=FieldDefinition("The identifier namespace stated."),
        meaning=Omitted,
    )
    identifier = computed_field(
        rows.shape.right.extract(lambda i: i.identifier),
        definition=FieldDefinition("The external identifier stated."),
        meaning=Omitted,
    )

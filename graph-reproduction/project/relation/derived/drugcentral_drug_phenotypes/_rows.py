"""Resolve each DrugCentral relationship's structure to its ChEMBL identifier."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field

from project.relation.source.drugcentral_identifiers import DrugcentralIdentifiers
from project.relation.source.drugcentral_omop_relationships import (
    DrugcentralOmopRelationships,
)

relationships = DrugcentralOmopRelationships.row_source()
identifiers = DrugcentralIdentifiers.row_source().where(
    lambda row: row.id_type.alter_rows().drop_null().equals("ChEMBL_ID")
)

rows = relationships.join(
    identifiers,
    on=lambda relationship, identifier: (
        relationship.struct_id,
        identifier.struct_id,
    ),
    how="inner",
)


class RelationshipIdentifiers(Stage(rows)):
    options = StageOptions(
        name="drugcentral_phenotype_relationship_identifiers",
        definition=Definition(
            grain="one row per relationship and ChEMBL identifier",
            identity=("relationship_id", "drug_id"),
        ),
    )

    relationship_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.id),
        meaning=Omitted,
    )
    struct_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.struct_id),
        meaning=Omitted,
    )
    relationship_name = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.relationship_name),
        meaning=Omitted,
    )
    umls_cui = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.umls_cui),
        meaning=Omitted,
    )
    drug_id = computed_field(
        rows.shape.right.extract(lambda identifier: identifier.identifier),
        meaning=Omitted,
    )

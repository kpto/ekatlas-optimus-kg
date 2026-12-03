"""Flatten each DrugCentral relationship joined to its canonical phenotype."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field

from project.relation.derived.phenotype_identity.relation import PhenotypeIdentity
from project.relation.source.drugcentral_omop_relationships import (
    DrugcentralOmopRelationships,
)

relationships = DrugcentralOmopRelationships.row_source().where(
    lambda row: row.relationship_name.alter_rows().drop_null().equals("indication")
    .or_(
        row.relationship_name.alter_rows().drop_null()
        .equals("contraindication")
    )
    .or_(
        row.relationship_name.alter_rows().drop_null().equals("off-label use")
    )
)
phenotypes = PhenotypeIdentity.row_source()

rows = relationships.join(
    phenotypes,
    on=lambda relationship, phenotype: (relationship.umls_cui, phenotype.umls_id),
    how="inner",
)


class PhenotypeConceptRows(Stage(rows)):
    options = StageOptions(
        name="drugcentral_phenotype_concept_rows",
        definition=Definition(
            grain="one row per relationship and canonical phenotype",
            identity=("node_id", "relationship_id"),
        ),
    )

    node_id = computed_field(
        rows.shape.right.extract(lambda phenotype: phenotype.hp_id)
        .alter_rows()
        .drop_null(),
        meaning=Omitted,
    )
    relationship_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.id),
        meaning=Omitted,
    )
    umls_cui = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.umls_cui),
        meaning=Omitted,
    )
    concept_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.concept_id),
        meaning=Omitted,
    )
    concept_name = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.concept_name),
        meaning=Omitted,
    )
    snomed_full_name = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.snomed_full_name),
        meaning=Omitted,
    )
    cui_semantic_type = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.cui_semantic_type),
        meaning=Omitted,
    )
    snomed_concept_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.snomed_concept_id),
        meaning=Omitted,
    )

"""Flatten each DrugCentral relationship joined to its canonical disease."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field

from project.relation.derived.disease_identity.relation import DiseaseIdentity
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
# The disease crosswalk is the disease partition; the platform states phenotype,
# process and anatomy concepts in the same register under their own namespaces, so
# a DrugCentral concept those namespaces hold is not a disease attribute.
diseases = DiseaseIdentity.row_source().where(
    lambda disease: disease.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        disease.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
    .and_(
        disease.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("UBERON").not_()
    )
)

rows = relationships.join(
    diseases,
    on=lambda relationship, disease: (relationship.umls_cui, disease.umls_id),
    how="inner",
)


class DiseaseConceptRows(Stage(rows)):
    options = StageOptions(
        name="drugcentral_disease_concept_rows",
        definition=Definition(
            grain="one row per relationship and canonical disease",
            identity=("node_id", "relationship_id"),
        ),
    )

    node_id = computed_field(
        rows.shape.right.extract(lambda disease: disease.disease_id)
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

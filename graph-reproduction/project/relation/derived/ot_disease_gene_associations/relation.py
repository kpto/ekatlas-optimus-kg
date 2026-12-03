"""One row per disease-target association whose disease is a disease concept."""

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

from project.relation.source.ot_associations import OpenTargetsAssociations

associations = OpenTargetsAssociations.row_source()

# The platform states phenotype, process and anatomy concepts in the same
# association table under their own namespaces; this relation is the disease
# partition, so those three namespaces are excluded here and read elsewhere.
rows = associations.where(
    lambda row: row.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        row.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
    .and_(
        row.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("UBERON").not_()
    )
)


class OpenTargetsDiseaseGeneAssociations(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_disease_gene_associations",
        contract=Contract(
            definition=Definition(
                grain="one row per disease-target association",
                identity=("disease_id", "target_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the aggregate associations whose disease is a disease "
                    "concept rather than a phenotype, process or anatomy concept, "
                    "for the disease-gene connection.",
                    limitations=(
                        Limitation(
                            "The platform states the phenotype, process and "
                            "anatomy branches in the same table; those rows are "
                            "read by the connection that owns their namespace."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "An association whose disease identifier is outside the "
                        "phenotype, process and anatomy namespaces is a "
                        "disease-gene assertion."
                    ),
                ),
            ),
        ),
    )

    disease_id = computed_field(
        associations.shape.disease_id,
        definition=FieldDefinition("The disease identifier."),
        meaning=Omitted,
    )
    target_id = computed_field(
        associations.shape.target_id,
        definition=FieldDefinition("The Ensembl gene identifier."),
        meaning=Omitted,
    )
    score = computed_field(
        associations.shape.score,
        definition=FieldDefinition("The aggregate association score."),
        meaning=Omitted,
    )
    evidence_count = computed_field(
        associations.shape.evidence_count,
        definition=FieldDefinition(
            "The number of evidence strings the platform states."
        ),
        meaning=Omitted,
    )

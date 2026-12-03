"""One row per association whose phenotype is a Human Phenotype Ontology concept."""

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

rows = associations.where(
    lambda row: row.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP")
)


class OpenTargetsPhenotypeGeneAssociations(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_phenotype_gene_associations",
        contract=Contract(
            definition=Definition(
                grain="one row per phenotype-target association",
                identity=("phenotype_id", "target_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the aggregate associations whose disease the platform "
                    "states under a Human Phenotype Ontology identifier, with the "
                    "canonical colon restored, for the phenotype-gene connection.",
                    limitations=(
                        Limitation(
                            "The platform writes the identifier with an underscore; "
                            "the colon is restored and no other identifier is "
                            "translated."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "An association whose disease identifier is in the "
                        "phenotype namespace is a phenotype-gene assertion."
                    ),
                ),
            ),
        ),
    )

    phenotype_id = computed_field(
        associations.shape.disease_id.alter_rows().drop_null().replace("_", ":"),
        definition=FieldDefinition("The HPO phenotype CURIE."),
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

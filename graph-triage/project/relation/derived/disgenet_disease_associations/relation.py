"""The published DisGeNET gene-disease relation."""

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

from project.relation.source.associations import DisgenetAssociations


rows = DisgenetAssociations.row_source().where(
    lambda association: association.disease_type.alter_rows()
    .drop_null()
    .equals("phenotype")
    .not_()
)


class DisgenetDiseaseAssociations(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disgenet_disease_associations",
        contract=Contract(
            definition=Definition(
                grain="one row per curated gene-disease association",
                identity=("gene_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the curated gene-disease associations DisGeNET states, "
                    "apart from the rows it classes as a phenotype.",
                    limitations=(
                        Limitation(
                            "The boundary between a disease and a phenotype is "
                            "DisGeNET's own classification, not the graph's."
                        ),
                        Limitation(
                            "The score is DisGeNET's own and is not comparable with "
                            "any other source's score."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row asserts one gene is associated with one disease."),
                ),
            ),
        ),
    )

    gene_id = computed_field(
        rows.shape.gene_id.alter_rows().drop_null(),
        definition=FieldDefinition("The NCBI gene identifier DisGeNET states."),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.gene_symbol,
        definition=FieldDefinition("The gene symbol DisGeNET states."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id.alter_rows().drop_null(),
        definition=FieldDefinition("The UMLS disease identifier DisGeNET states."),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.disease_name,
        definition=FieldDefinition("The disease name DisGeNET states."),
        meaning=Omitted,
    )
    score = computed_field(
        rows.shape.score,
        definition=FieldDefinition("The DisGeNET association score."),
        meaning=Omitted,
    )

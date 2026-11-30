"""The published DisGeNET gene-phenotype relation."""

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
)


class DisgenetPhenotypeAssociations(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disgenet_phenotype_associations",
        contract=Contract(
            definition=Definition(
                grain="one row per curated gene-phenotype association",
                identity=("gene_id", "phenotype_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the curated gene-phenotype associations DisGeNET states.",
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
                    Claim(
                        "One row asserts one gene is associated with one phenotype."
                    ),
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
    phenotype_id = computed_field(
        rows.shape.disease_id.alter_rows().drop_null(),
        definition=FieldDefinition(
            "The UMLS phenotype identifier DisGeNET states."
        ),
        meaning=Omitted,
    )
    phenotype_name = computed_field(
        rows.shape.disease_name,
        definition=FieldDefinition("The phenotype name DisGeNET states."),
        meaning=Omitted,
    )
    score = computed_field(
        rows.shape.score,
        definition=FieldDefinition("The DisGeNET association score."),
        meaning=Omitted,
    )

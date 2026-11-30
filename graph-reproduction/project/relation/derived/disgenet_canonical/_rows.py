"""Resolve each curated association's gene to the canonical gene identifier."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.expression.trim_text import trim_text
from project.relation.derived.gene_identity.relation import GeneIdentity
from project.relation.source.associations import DisgenetAssociations

associations = DisgenetAssociations.row_source()
genes = GeneIdentity.row_source()

rows = associations.join(
    genes,
    on=lambda a, g: (
        trim_text(a.gene_id.alter_rows().drop_null()),
        g.ncbi_id,
    ),
    how="left",
)


class GeneResolvedAssociations(Stage(rows)):
    options = StageOptions(
        name="gene_resolved_associations",
        definition=Definition(
            grain="one row per curated association and resolved gene",
            identity=("disease_id", "gene_id"),
        ),
    )

    disease_id = computed_field(
        rows.shape.left.extract(lambda a: a.disease_id), meaning=Omitted
    )
    disease_name = computed_field(
        rows.shape.left.extract(lambda a: a.disease_name), meaning=Omitted
    )
    gene_id = computed_field(
        rows.shape.right.extract(lambda g: g.ensembl_id).default_to(
            trim_text(
                rows.shape.left.extract(lambda a: a.gene_id)
                .alter_rows()
                .drop_null()
            )
        ),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.left.extract(lambda a: a.gene_symbol), meaning=Omitted
    )
    disease_type = computed_field(
        rows.shape.left.extract(lambda a: a.disease_type), meaning=Omitted
    )
    score = computed_field(
        rows.shape.left.extract(lambda a: a.score), meaning=Omitted
    )
    dsi = computed_field(
        rows.shape.left.extract(lambda a: a.dsi), meaning=Omitted
    )
    dpi = computed_field(
        rows.shape.left.extract(lambda a: a.dpi), meaning=Omitted
    )
    ei = computed_field(
        rows.shape.left.extract(lambda a: a.ei), meaning=Omitted
    )
    year_initial = computed_field(
        rows.shape.left.extract(lambda a: a.year_initial), meaning=Omitted
    )
    year_final = computed_field(
        rows.shape.left.extract(lambda a: a.year_final), meaning=Omitted
    )
    nof_pmids = computed_field(
        rows.shape.left.extract(lambda a: a.nof_pmids), meaning=Omitted
    )
    nof_snps = computed_field(
        rows.shape.left.extract(lambda a: a.nof_snps), meaning=Omitted
    )

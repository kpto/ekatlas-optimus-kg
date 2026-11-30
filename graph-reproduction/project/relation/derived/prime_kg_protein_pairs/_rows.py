"""Resolve each protein-interaction endpoint to the canonical gene identifier."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.expression.trim_text import trim_text
from project.relation.derived.gene_identity.relation import GeneIdentity
from project.relation.source.prime_kg_edges import PrimeKgEdges

edges = PrimeKgEdges.row_source().where(
    lambda row: row.relation.alter_rows().drop_null().equals("protein_protein")
)
genes = GeneIdentity.row_source()

with_source = edges.join(
    genes,
    on=lambda e, g: (
        trim_text(e.x_id.alter_rows().drop_null()),
        g.ncbi_id,
    ),
    how="left",
)


class ProteinSourceResolved(Stage(with_source)):
    options = StageOptions(
        name="protein_source_resolved",
        definition=Definition(
            grain="one row per interaction and resolved source",
            identity=("x_gene_id", "y_id"),
        ),
    )

    x_gene_id = computed_field(
        with_source.shape.right.extract(lambda g: g.ensembl_id).default_to(
            trim_text(
                with_source.shape.left.extract(lambda e: e.x_id)
                .alter_rows()
                .drop_null()
            )
        ),
        meaning=Omitted,
    )
    x_name = computed_field(
        with_source.shape.left.extract(lambda e: e.x_name), meaning=Omitted
    )
    y_id = computed_field(
        with_source.shape.left.extract(lambda e: e.y_id), meaning=Omitted
    )
    y_name = computed_field(
        with_source.shape.left.extract(lambda e: e.y_name), meaning=Omitted
    )


with_target = ProteinSourceResolved.row_source().join(
    genes,
    on=lambda r, g: (
        trim_text(r.y_id.alter_rows().drop_null()),
        g.ncbi_id,
    ),
    how="left",
)


class ProteinPairs(Stage(with_target)):
    options = StageOptions(
        name="protein_pairs",
        definition=Definition(
            grain="one row per interaction and resolved endpoints",
            identity=("x_gene_id", "y_gene_id"),
        ),
    )

    x_gene_id = computed_field(
        with_target.shape.left.extract(lambda r: r.x_gene_id), meaning=Omitted
    )
    y_gene_id = computed_field(
        with_target.shape.right.extract(lambda g: g.ensembl_id).default_to(
            trim_text(
                with_target.shape.left.extract(lambda r: r.y_id)
                .alter_rows()
                .drop_null()
            )
        ),
        meaning=Omitted,
    )
    x_name = computed_field(
        with_target.shape.left.extract(lambda r: r.x_name), meaning=Omitted
    )
    y_name = computed_field(
        with_target.shape.left.extract(lambda r: r.y_name), meaning=Omitted
    )

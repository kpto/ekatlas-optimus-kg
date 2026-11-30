"""Bind the PrimeKG protein-protein edges to the gene-gene edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.gene.interaction__gene import GeneGeneEdge
from project.relation.source.prime_kg_edges import PrimeKgEdges


gene_gene_binding = edge_binding(
    target=GeneGeneEdge,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null().equals("protein_protein")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.x_id.alter_rows().drop_null().append("::GEN-GEN::").append(
            row.y_id.alter_rows().drop_null()
        ),
        source_build_key=row.x_id.alter_rows().drop_null(),
        target_build_key=row.y_id.alter_rows().drop_null(),
        properties=GeneGeneEdge(
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["prime_kg"]),
        ),
    ),
    name="prime_kg_gene_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the GEN-GEN use as the "
                "interaction a consumer follows between two genes: each "
                "prime_kg_edges protein_protein row supplies one gene-to-gene edge "
                "keyed by the two Entrez identifiers, covering every protein "
                "interaction the file states.",
                limitations=(
                    Limitation(
                        "The endpoints are the file's Entrez identifiers; a gene "
                        "reached only through an Ensembl key remains a separate "
                        "node. The interaction is not a directed mechanism."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG protein-protein row produces one gene-to-gene edge."),),
        ),
    ),
)

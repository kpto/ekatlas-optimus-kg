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
from project.relation.derived.prime_kg_protein_pairs.relation import (
    PrimeKgProteinPairs,
)


gene_gene_binding = edge_binding(
    target=GeneGeneEdge,
    rows=PrimeKgProteinPairs.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.x_gene_id.append("::GEN-GEN::").append(
            row.y_gene_id
        ),
        source_build_key=row.x_gene_id,
        target_build_key=row.y_gene_id,
        properties=GeneGeneEdge(
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["prime_kg"]),
            relation_assertions=value_expression(["prime_kg"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="prime_kg_gene_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_protein_pairs relation fulfils the GEN-GEN use as the "
                "interaction a consumer follows between two genes: each "
                "prime_kg_protein_pairs row supplies one gene-to-gene edge keyed by "
                "the canonical identifiers the gene crosswalk places its endpoints "
                "under, covering every protein interaction the file states.",
                limitations=(
                    Limitation(
                        "An endpoint the crosswalk does not resolve keeps its Entrez "
                        "identifier. The interaction is not a directed mechanism."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG protein-protein row produces one gene-to-gene edge."),),
        ),
    ),
)

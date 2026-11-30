"""Bind the PrimeKG protein-interaction sources to the gene record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.gene.node import GeneNode
from project.relation.source.prime_kg_edges import PrimeKgEdges


prime_kg_gene_source_binding = node_binding(
    target=GeneNode,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null().equals("protein_protein")
    ),
    bind=lambda row: NodeValues(
        build_key=row.x_id.alter_rows().drop_null(),
        properties=GeneNode(name=row.x_name),
    ),
    name="prime_kg_gene_source",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the gene record use as the "
                "molecular endpoint of an interaction: each prime_kg_edges "
                "protein_protein row supplies one gene node keyed by its Entrez "
                "identifier from the source side, covering every gene the file "
                "names, and a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The key is an Entrez identifier; a gene reached only "
                        "through an Ensembl key remains a separate record."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG protein source row produces one gene node."),),
        ),
    ),
)

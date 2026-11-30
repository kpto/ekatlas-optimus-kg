"""Bind the PrimeKG protein-interaction targets to the gene record."""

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


prime_kg_gene_target_binding = node_binding(
    target=GeneNode,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null().equals("protein_protein")
    ),
    bind=lambda row: NodeValues(
        build_key=row.y_id.alter_rows().drop_null(),
        properties=GeneNode(name=row.y_name),
    ),
    name="prime_kg_gene_target",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the gene record use as the "
                "molecular endpoint of an interaction: each prime_kg_edges "
                "protein_protein row supplies one gene node keyed by its Entrez "
                "identifier from the target side, covering every gene the file "
                "names, and a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The key is an Entrez identifier; the two sides of an "
                        "interaction are published by two bindings because one row "
                        "names two endpoints."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG protein target row produces one gene node."),),
        ),
    ),
)

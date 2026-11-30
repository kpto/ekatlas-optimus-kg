"""Bind the PrimeKG exposure-protein targets to the gene record."""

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


prime_kg_exposure_gene_binding = node_binding(
    target=GeneNode,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null().equals("exposure_protein")
    ).where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: NodeValues(
        build_key=row.y_id.alter_rows().drop_null(),
        properties=GeneNode(name=row.y_name),
    ),
    name="prime_kg_exposure_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the gene record use as the "
                "molecular endpoint of an exposure connection: each prime_kg_edges "
                "exposure_protein row supplies one gene node keyed by its Entrez "
                "identifier, covering every gene the file names, and a row with a "
                "blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "This binding exists so an exposure-gene edge resolves; its "
                        "key is an Entrez identifier."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-protein row produces one gene node."),),
        ),
    ),
)

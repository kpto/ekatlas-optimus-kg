"""Bind the DisGeNET rows to the gene record."""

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
from project.relation.source.associations import DisgenetAssociations


gene_binding = node_binding(
    target=GeneNode,
    rows=DisgenetAssociations.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.gene_id.alter_rows().drop_null(),
        properties=GeneNode(name=row.gene_symbol),
    ),
    name="disgenet_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_associations relation fulfils the gene record use as a "
                "supporting entity the analyst can follow from a drug: each "
                "disgenet_associations row supplies one gene node keyed by its NCBI "
                "identifier, covering every gene the file names, and a row with a "
                "blank gene identifier supplies no node.",
                limitations=(
                    Limitation(
                        "It lists only genes DisGeNET associates, not the whole gene "
                        "register."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET row produces one gene node."),),
        ),
    ),
)

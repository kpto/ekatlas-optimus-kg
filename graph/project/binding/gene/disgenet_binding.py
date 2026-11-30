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


disgenet_gene_binding = node_binding(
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
                "The disgenet_associations relation fulfils the gene record use as the "
                "molecular endpoint of a disease connection: each disgenet_associations "
                "row supplies one gene node keyed by its NCBI identifier, covering "
                "every gene the file names, and a row with a blank gene identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "This binding adds only genes DisGeNET names; the HGNC register "
                        "adds the rest."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET row produces one gene node."),),
        ),
    ),
)

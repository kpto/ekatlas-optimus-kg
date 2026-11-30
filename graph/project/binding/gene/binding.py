"""Bind the approved-gene rows to the gene record."""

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
from project.relation.source.genes import GeneNames


gene_binding = node_binding(
    target=GeneNode,
    rows=GeneNames.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.ncbi_gene_id.alter_rows().drop_null(),
        properties=GeneNode(name=row.symbol),
    ),
    name="hgnc_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The gene_names relation fulfils the gene record use as the molecular "
                "entity a consumer traverses to: each gene_names row supplies one gene "
                "node keyed by its NCBI identifier, covering every approved gene the "
                "register lists, and a row whose NCBI identifier is blank supplies no "
                "node.",
                limitations=(
                    Limitation(
                        "The record is keyed by the NCBI identifier the register "
                        "states, not yet by the Ensembl identifier a crosswalk would "
                        "supply."
                    ),
                ),
            ),
            claims=(Claim("One approved-gene row produces one gene node."),),
        ),
    ),
)

"""Bind the Open Targets target rows to the gene record."""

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
from project.relation.source.open_targets_targets import OpenTargetsTargets


target_binding = node_binding(
    target=GeneNode,
    rows=OpenTargetsTargets.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=GeneNode(name=row.approved_symbol),
    ),
    name="open_targets_gene_target",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The open_targets_targets relation fulfils the gene record use as the "
                "molecular entity a drug mechanism points at: each "
                "open_targets_targets row supplies one gene node keyed by its Ensembl "
                "identifier, covering every target the file names, and a row with a "
                "blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "Its key is the Ensembl identifier, so a gene named only by "
                        "NCBI is a separate node from the DisGeNET gene record."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets target row produces one gene node."),),
        ),
    ),
)

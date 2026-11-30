"""Bind the Open Targets targets to the gene record."""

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
from project.relation.source.ot_targets import OpenTargetsTargets


opentargets_gene_binding = node_binding(
    target=GeneNode,
    rows=OpenTargetsTargets.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=GeneNode(name=row.symbol),
    ),
    name="opentargets_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_targets relation fulfils the gene record use as the Ensembl-keyed "
                "molecular endpoint of a disease connection: each ot_targets row "
                "supplies one gene node keyed by its Ensembl identifier, covering "
                "every target Open Targets lists, and a row with a blank identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "Its key is an Ensembl id, a different space from the NCBI key "
                        "the register bindings use; a crosswalk is not yet built."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets target row produces one gene node."),),
        ),
    ),
)

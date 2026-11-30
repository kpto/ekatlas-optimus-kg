"""Bind the Bgee expression genes to the gene record."""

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
from project.relation.source.bgee_expression import BgeeExpression


bgee_gene_binding = node_binding(
    target=GeneNode,
    rows=BgeeExpression.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.gene_id.alter_rows().drop_null(),
        properties=GeneNode(name=row.gene_name),
    ),
    name="bgee_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The bgee_expression relation fulfils the gene record use as the "
                "molecular endpoint of an expression connection: each "
                "bgee_expression row supplies one gene node keyed by its Ensembl "
                "identifier, covering every gene the calls name, and a row with a "
                "blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "This binding covers the Ensembl genes the target register "
                        "omits; it exists so an anatomy-gene edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One Bgee gene row produces one gene node."),),
        ),
    ),
)

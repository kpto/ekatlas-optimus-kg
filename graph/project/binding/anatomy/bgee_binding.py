"""Bind the Bgee expression anatomies to the anatomy record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.anatomy.node import AnatomyNode
from project.relation.source.bgee_expression import BgeeExpression


bgee_anatomy_binding = node_binding(
    target=AnatomyNode,
    rows=BgeeExpression.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.anatomy_id.alter_rows().drop_null(),
        properties=AnatomyNode(name=row.anatomy_name),
    ),
    name="bgee_anatomy",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The bgee_expression relation fulfils the anatomy record use as the "
                "tissue a consumer traverses to: each bgee_expression row supplies "
                "one anatomy node keyed by its UBERON or CL identifier, covering "
                "every anatomical entity the calls name, and a row with a blank "
                "identifier supplies no node.",
                limitations=(
                    Limitation(
                        "This binding covers the anatomy identifiers that a "
                        "human-view subset omits; it exists so an anatomy-gene edge "
                        "resolves."
                    ),
                ),
            ),
            claims=(Claim("One Bgee anatomy row produces one anatomy node."),),
        ),
    ),
)

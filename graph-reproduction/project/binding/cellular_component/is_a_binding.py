"""Bind the GO component is_a parents to the cellular-component record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)
from ekatlas.kernel import ArrayType, NullableType, STR

from project.graph.cellular_component.node import CellularComponentNode
from project.relation.derived.go_is_a_edges.relation import GoIsAEdges


cellular_component_is_a_binding = node_binding(
    target=CellularComponentNode,
    rows=GoIsAEdges.row_source().where(
        lambda row: row.namespace.alter_rows().drop_null()
        .equals("cellular_component")
    ),
    bind=lambda row: NodeValues(
        build_key=row.obj.alter_rows().drop_null(),
        properties=CellularComponentNode(
            definition=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["go"]),

            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="go_cellular_component_parent",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_is_a_edges relation fulfils the cellular-component record "
                "use as the broader class a consumer traverses to: each "
                "go_is_a_edges row in the component namespace supplies one "
                "cellular-component node keyed by the parent identifier, covering "
                "the upper-ontology parents the GO release does not list as "
                "component classes themselves.",
                limitations=(
                    Limitation(
                        "An upper-ontology parent (such as CARO or UBERON) is "
                        "published under the child's component namespace because "
                        "the edge class is the endpoint pair; the parent states no "
                        "component name here."
                    ),
                ),
            ),
            claims=(Claim("One component is_a parent produces one component node."),),
        ),
    ),
)

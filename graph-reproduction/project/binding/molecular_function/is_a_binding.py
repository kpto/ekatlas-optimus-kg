"""Bind the GO function is_a parents to the molecular-function record."""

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

from project.graph.molecular_function.node import MolecularFunctionNode
from project.relation.derived.go_is_a_edges.relation import GoIsAEdges


molecular_function_is_a_binding = node_binding(
    target=MolecularFunctionNode,
    rows=GoIsAEdges.row_source().where(
        lambda row: row.namespace.alter_rows().drop_null()
        .equals("molecular_function")
    ),
    bind=lambda row: NodeValues(
        build_key=row.obj.alter_rows().drop_null(),
        properties=MolecularFunctionNode(
            definition=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["go"]),

            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="go_molecular_function_parent",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_is_a_edges relation fulfils the molecular-function record "
                "use as the broader class a consumer traverses to: each "
                "go_is_a_edges row in the function namespace supplies one "
                "molecular-function node keyed by the parent identifier, covering "
                "the upper-ontology parents the GO release does not list as "
                "function classes themselves.",
                limitations=(
                    Limitation(
                        "An upper-ontology parent (such as BFO) is published under "
                        "the child's function namespace because the edge class is "
                        "the endpoint pair; the parent states no function name "
                        "here."
                    ),
                ),
            ),
            claims=(Claim("One function is_a parent produces one function node."),),
        ),
    ),
)

"""Bind the GO process is_a parents to the biological-process record."""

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

from project.graph.biological_process.node import BiologicalProcessNode
from project.relation.derived.go_is_a_edges.relation import GoIsAEdges


biological_process_is_a_binding = node_binding(
    target=BiologicalProcessNode,
    rows=GoIsAEdges.row_source().where(
        lambda row: row.namespace.alter_rows().drop_null()
        .equals("biological_process")
    ),
    bind=lambda row: NodeValues(
        build_key=row.obj.alter_rows().drop_null(),
        properties=BiologicalProcessNode(
            definition=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            code=value_expression(None, logical_type=NullableType(STR)),
            obsolete_terms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            sources=value_expression(["go"]),

            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="go_biological_process_parent",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_is_a_edges relation fulfils the biological-process record "
                "use as the broader class a consumer traverses to: each "
                "go_is_a_edges row in the process namespace supplies one "
                "biological-process node keyed by the parent identifier, covering "
                "the upper-ontology parents the GO release does not list as "
                "process classes themselves.",
                limitations=(
                    Limitation(
                        "An upper-ontology parent (such as BFO) is published under "
                        "the child's process namespace because the edge class is "
                        "the endpoint pair; the parent states no process name here."
                    ),
                ),
            ),
            claims=(Claim("One process is_a parent produces one process node."),),
        ),
    ),
)

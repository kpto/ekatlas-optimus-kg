"""Bind the GO component is_a edges to the cellular-component-component edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.cellular_component.is_a__cellular_component import (
    CellularComponentCellularComponentEdge,
)
from project.relation.derived.go_is_a_edges.relation import GoIsAEdges


cellular_component_cellular_component_binding = edge_binding(
    target=CellularComponentCellularComponentEdge,
    rows=GoIsAEdges.row_source().where(
        lambda row: row.namespace.alter_rows().drop_null()
        .equals("cellular_component")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.subject.alter_rows().drop_null().append("::CCO-CCO::").append(
            row.obj.alter_rows().drop_null()
        ),
        source_build_key=row.subject.alter_rows().drop_null(),
        target_build_key=row.obj.alter_rows().drop_null(),
        properties=CellularComponentCellularComponentEdge(
            relation=value_expression("IS_A"),
            sources=value_expression(["go"]),
            relation_assertions=value_expression(["go"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="go_cellular_component_cellular_component",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_is_a_edges relation fulfils the CCO-CCO use as the "
                "classification a consumer follows from a cellular component to a "
                "broader component: each go_is_a_edges row in the component "
                "namespace supplies one component-to-component edge keyed by the "
                "child and parent GO identifiers, covering every is_a assertion "
                "the ontology states.",
                limitations=(
                    Limitation(
                        "The edge is a classification within one ontology, not a "
                        "spatial containment of one structure in another."
                    ),
                ),
            ),
            claims=(Claim("One component is_a edge produces one edge."),),
        ),
    ),
)

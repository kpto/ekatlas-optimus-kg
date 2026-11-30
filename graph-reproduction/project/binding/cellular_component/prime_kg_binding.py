"""Bind the PrimeKG exposure-component targets to the cellular-component record."""

from ekatlas import (
    value_expression,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.expression.go_curie import go_curie
from ekatlas.kernel import ArrayType, NullableType, STR

from project.graph.cellular_component.node import CellularComponentNode
from project.relation.source.prime_kg_edges import PrimeKgEdges


prime_kg_cellular_component_binding = node_binding(
    target=CellularComponentNode,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null()
        .equals("exposure_cellcomp")
    ).where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: NodeValues(
        build_key=row.y_id.alter_rows().drop_null().custom_op(go_curie),
        properties=CellularComponentNode(
            definition=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["prime_kg"]),
name=row.y_name),
    ),
    name="prime_kg_cellular_component",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the cellular-component record "
                "use as the location a consumer traverses to: each prime_kg_edges "
                "exposure_cellcomp row supplies one cellular-component node keyed by "
                "the GO CURIE recovered from the file's term number, covering every "
                "component the file names, and a row with a blank identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "This binding exists so an exposure-component edge resolves; "
                        "the key is recovered from an unpadded term number."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-component row produces one component node."),),
        ),
    ),
)

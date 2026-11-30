"""Bind the PrimeKG exposure-function targets to the molecular-function record."""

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

from project.graph.molecular_function.node import MolecularFunctionNode
from project.relation.source.prime_kg_edges import PrimeKgEdges


prime_kg_molecular_function_binding = node_binding(
    target=MolecularFunctionNode,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null()
        .equals("exposure_molfunc")
    ).where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: NodeValues(
        build_key=row.y_id.alter_rows().drop_null().custom_op(go_curie),
        properties=MolecularFunctionNode(
            definition=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["prime_kg"]),
name=row.y_name),
    ),
    name="prime_kg_molecular_function",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the molecular-function record "
                "use as the activity a consumer traverses to: each prime_kg_edges "
                "exposure_molfunc row supplies one molecular-function node keyed by "
                "the GO CURIE recovered from the file's term number, covering every "
                "function the file names, and a row with a blank identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "This binding exists so an exposure-function edge resolves; "
                        "the key is recovered from an unpadded term number."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-function row produces one function node."),),
        ),
    ),
)

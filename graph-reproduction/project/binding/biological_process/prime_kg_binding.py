"""Bind the PrimeKG exposure-process targets to the biological-process record."""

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

from project.graph.biological_process.node import BiologicalProcessNode
from project.relation.source.prime_kg_edges import PrimeKgEdges


prime_kg_biological_process_binding = node_binding(
    target=BiologicalProcessNode,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null()
        .equals("exposure_bioprocess")
    ).where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: NodeValues(
        build_key=row.y_id.alter_rows().drop_null().custom_op(go_curie),
        properties=BiologicalProcessNode(
            definition=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            code=value_expression(None, logical_type=NullableType(STR)),
            obsolete_terms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            sources=value_expression(["prime_kg"]),
name=row.y_name),
    ),
    name="prime_kg_biological_process",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the biological-process record "
                "use as the process a consumer traverses to: each prime_kg_edges "
                "exposure_bioprocess row supplies one biological-process node keyed "
                "by the GO CURIE recovered from the file's term number, covering "
                "every process the file names, and a row with a blank identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "This binding exists so an exposure-process edge resolves; "
                        "the key is recovered from an unpadded term number."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-process row produces one process node."),),
        ),
    ),
)

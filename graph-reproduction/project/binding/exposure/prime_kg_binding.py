"""Bind the PrimeKG exposure stressors to the exposure record."""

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

from ekatlas.kernel import NullableType, STR

from project.graph.exposure.node import ExposureNode
from project.relation.source.prime_kg_edges import PrimeKgEdges


prime_kg_exposure_binding = node_binding(
    target=ExposureNode,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: NodeValues(
        build_key=row.x_id.alter_rows().drop_null(),
        properties=ExposureNode(
            source_categories=value_expression(None, logical_type=NullableType(STR)),
            source_details=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["prime_kg"]),
name=row.x_name),
    ),
    name="prime_kg_exposure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the exposure record use as the "
                "environmental factor a consumer traverses to: each prime_kg_edges "
                "row whose source is an exposure supplies one exposure node keyed by "
                "its MeSH identifier, covering every stressor the file names, and a "
                "row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "This binding covers the stressors the exposure-event file "
                        "omits; it exists so an exposure edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-source row produces one exposure node."),),
        ),
    ),
)

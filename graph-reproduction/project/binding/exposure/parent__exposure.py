"""Bind the PrimeKG exposure-exposure edges to the exposure-exposure edge."""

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

from project.graph.exposure.parent__exposure import ExposureExposureEdge
from project.relation.source.prime_kg_edges import PrimeKgEdges


exposure_exposure_binding = edge_binding(
    target=ExposureExposureEdge,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null()
        .equals("exposure_exposure")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.x_id.alter_rows().drop_null().append("::EXP-EXP::").append(
            row.y_id.alter_rows().drop_null()
        ),
        source_build_key=row.x_id.alter_rows().drop_null(),
        target_build_key=row.y_id.alter_rows().drop_null(),
        properties=ExposureExposureEdge(
            relation=value_expression("PARENT"),
            sources=value_expression(["prime_kg"]),
            relation_assertions=value_expression(["prime_kg"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="prime_kg_exposure_exposure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the EXP-EXP use as the "
                "classification a consumer follows from an exposure to a broader "
                "one: each prime_kg_edges exposure_exposure row supplies one "
                "exposure-to-exposure edge keyed by the parent and child MeSH "
                "identifiers, covering every hierarchy assertion the file states.",
                limitations=(
                    Limitation(
                        "The relation is a vocabulary hierarchy between stressor "
                        "categories, not a co-exposure."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-exposure row produces one edge."),),
        ),
    ),
)

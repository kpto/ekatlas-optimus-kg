"""Bind the PrimeKG exposure-component edges to the exposure-component edge."""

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

from project.expression.go_curie import go_curie
from project.graph.exposure.cellular_component_association__cellular_component import (
    ExposureCellularComponentEdge,
)
from project.relation.source.prime_kg_edges import PrimeKgEdges


exposure_cellular_component_binding = edge_binding(
    target=ExposureCellularComponentEdge,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null()
        .equals("exposure_cellcomp")
    ).where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.x_id.alter_rows().drop_null().append("::EXP-CCO::").append(
            row.y_id.alter_rows().drop_null().custom_op(go_curie)
        ),
        source_build_key=row.x_id.alter_rows().drop_null(),
        target_build_key=row.y_id.alter_rows().drop_null().custom_op(go_curie),
        properties=ExposureCellularComponentEdge(
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["prime_kg"]),
            relation_assertions=value_expression(["prime_kg"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="prime_kg_exposure_cellular_component",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the EXP-CCO use as the "
                "cross-domain link a consumer follows from an exposure to a "
                "cellular component: each prime_kg_edges exposure_cellcomp row "
                "supplies one exposure-to-component edge keyed by the MeSH stressor "
                "and a GO term identifier recovered from the file's term number, "
                "covering every exposure-component interaction the file states.",
                limitations=(
                    Limitation(
                        "The GO identifier is recovered from the file's unpadded "
                        "term number; the relation is a small, sparse slice of the "
                        "file."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-component row produces one edge."),),
        ),
    ),
)

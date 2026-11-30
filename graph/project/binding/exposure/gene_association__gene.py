"""Bind the PrimeKG exposure-protein edges to the exposure-gene edge."""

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

from project.graph.exposure.gene_association__gene import ExposureGeneEdge
from project.relation.source.prime_kg_edges import PrimeKgEdges


exposure_gene_binding = edge_binding(
    target=ExposureGeneEdge,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null().equals("exposure_protein")
    ).where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.x_id.alter_rows().drop_null().append("::EXP-GEN::").append(
            row.y_id.alter_rows().drop_null()
        ),
        source_build_key=row.x_id.alter_rows().drop_null(),
        target_build_key=row.y_id.alter_rows().drop_null(),
        properties=ExposureGeneEdge(
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["prime_kg"]),
        ),
    ),
    name="prime_kg_exposure_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the EXP-GEN use as the "
                "cross-domain link a consumer follows from an exposure to a gene: "
                "each prime_kg_edges exposure_protein row supplies one "
                "exposure-to-gene edge keyed by the MeSH stressor and Entrez gene "
                "identifiers, covering every exposure-gene interaction the file "
                "states.",
                limitations=(
                    Limitation(
                        "The relation states an interaction the file records, not "
                        "a dose-response and not a receptor identity."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-protein row produces one exposure-to-gene edge."),),
        ),
    ),
)

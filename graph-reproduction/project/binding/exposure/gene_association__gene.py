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
from project.relation.derived.prime_kg_exposure_gene.relation import (
    PrimeKgExposureGene,
)


exposure_gene_binding = edge_binding(
    target=ExposureGeneEdge,
    rows=PrimeKgExposureGene.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.exposure_id.alter_rows().drop_null().append("::EXP-GEN::").append(
            row.gene_id
        ),
        source_build_key=row.exposure_id.alter_rows().drop_null(),
        target_build_key=row.gene_id,
        properties=ExposureGeneEdge(
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["prime_kg"]),
            relation_assertions=value_expression(["prime_kg"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="prime_kg_exposure_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_exposure_gene relation fulfils the EXP-GEN use as the "
                "cross-domain link a consumer follows from an exposure to a gene: "
                "each prime_kg_exposure_gene row supplies one exposure-to-gene edge "
                "keyed by the MeSH stressor and canonical gene identifiers, covering "
                "every exposure-gene interaction the file states.",
                limitations=(
                    Limitation(
                        "The relation states an interaction the file records, not a "
                        "dose-response and not a receptor identity; an endpoint the "
                        "crosswalk does not resolve keeps its Entrez identifier."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-protein row produces one exposure-to-gene edge."),),
        ),
    ),
)

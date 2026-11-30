"""Bind the DisGeNET rows to the disease-gene edge."""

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

from project.graph.disease.gene_association__gene import DiseaseGeneEdge
from project.relation.source.associations import DisgenetAssociations


gene_association_binding = edge_binding(
    target=DiseaseGeneEdge,
    rows=DisgenetAssociations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.alter_rows().drop_null().append("::DIS-GEN::").append(
            row.gene_id.alter_rows().drop_null()
        ),
        source_build_key=row.disease_id.alter_rows().drop_null(),
        target_build_key=row.gene_id.alter_rows().drop_null(),
        properties=DiseaseGeneEdge(
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["disgenet"]),
        ),
    ),
    name="disgenet_disease_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_associations relation fulfils the DIS-GEN use as the "
                "cross-domain link a consumer follows from a disease to a gene: each "
                "disgenet_associations row supplies one disease-to-gene edge keyed by "
                "the disease and gene identifiers, covering every association the file "
                "states.",
                limitations=(
                    Limitation(
                        "Only the endpoint identity is fixed here; the DisGeNET score "
                        "is not yet written to the edge."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET row produces one disease-to-gene edge."),),
        ),
    ),
)

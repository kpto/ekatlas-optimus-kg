"""Bind the Open Targets associations to the disease-gene edge."""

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
from project.relation.source.ot_associations import OpenTargetsAssociations


opentargets_disease_gene_binding = edge_binding(
    target=DiseaseGeneEdge,
    rows=OpenTargetsAssociations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.alter_rows().drop_null().append("::DIS-GEN::").append(
            row.target_id.alter_rows().drop_null()
        ),
        source_build_key=row.disease_id.alter_rows().drop_null(),
        target_build_key=row.target_id.alter_rows().drop_null(),
        properties=DiseaseGeneEdge(
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["open_targets"]),
        ),
    ),
    name="opentargets_disease_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_associations relation fulfils the DIS-GEN use as a second, "
                "independent cross-domain link from a disease to a gene: each "
                "ot_associations row supplies one disease-to-gene edge keyed by the "
                "disease and Ensembl target identifiers, covering every aggregate "
                "association the platform states.",
                limitations=(
                    Limitation(
                        "The Open Targets score is not written to the edge yet, and its "
                        "Ensembl target key is not crosswalked to the NCBI key the "
                        "DisGeNET edges use."
                    ),
                ),
            ),
            claims=(
                Claim("One Open Targets association row produces one disease-to-gene edge."),
            ),
        ),
    ),
)

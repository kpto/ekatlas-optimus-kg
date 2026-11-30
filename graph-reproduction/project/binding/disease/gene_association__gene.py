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

from ekatlas.kernel import NullableType, STR

from project.graph.disease.gene_association__gene import DiseaseGeneEdge
from project.relation.derived.disgenet_canonical.relation import DisgenetCanonical


gene_association_binding = edge_binding(
    target=DiseaseGeneEdge,
    rows=DisgenetCanonical.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.append("::DIS-GEN::").append(
            row.gene_id
        ),
        source_build_key=row.disease_id,
        target_build_key=row.gene_id,
        properties=DiseaseGeneEdge(
            disease_specificity_index=row.dsi,
            disease_pleiotropy_index=row.dpi,
            evidence_index=row.ei,
            disgenet_score=row.score,
            year_initial=row.year_initial,
            year_final=row.year_final,
            number_of_pmids=row.nof_pmids,
            number_of_snps=row.nof_snps,
            evidence_score=row.score,
            evidence_count=value_expression(None, logical_type=NullableType(STR)),
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["disgenet"]),
            relation_assertions=value_expression(["disgenet"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="disgenet_disease_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_canonical relation fulfils the DIS-GEN use as the "
                "cross-domain link a consumer follows from a disease to a gene: each "
                "disgenet_canonical row supplies one disease-to-gene edge keyed by "
                "the canonical disease and gene identifiers, so it meets an Open "
                "Targets edge on both nodes, covering every association the file "
                "states.",
                limitations=(
                    Limitation(
                        "An endpoint the crosswalks do not resolve keeps its DisGeNET "
                        "identifier; the DisGeNET score is not written to the edge."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET row produces one disease-to-gene edge."),),
        ),
    ),
)

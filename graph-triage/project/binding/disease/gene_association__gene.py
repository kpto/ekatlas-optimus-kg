"""Bind the DisGeNET disease rows to the disease-gene support edge."""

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
from project.relation.derived.disgenet_disease_associations.relation import (
    DisgenetDiseaseAssociations,
)


gene_association_binding = edge_binding(
    target=DiseaseGeneEdge,
    rows=DisgenetDiseaseAssociations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.append("::DIS-GEN::").append(row.gene_id),
        source_build_key=row.disease_id,
        target_build_key=row.gene_id,
        properties=DiseaseGeneEdge(
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["disgenet"]),
        ),
    ),
    name="disgenet_disease_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_disease_associations rows of disgenet_associations "
                "fulfil the DIS-GEN support use as the genetic evidence the analyst "
                "weighs against a drug assertion: each row supplies one "
                "disease-to-gene edge, keyed by the disease and gene identifiers, "
                "covering every disease association the file states.",
                limitations=(
                    Limitation(
                        "It excludes the rows DisGeNET classes as a phenotype; those "
                        "supply the PHE-GEN support edge instead."
                    ),
                    Limitation(
                        "The DisGeNET score is not yet written to the edge; the "
                        "endpoints and the relation value are."
                    ),
                ),
            ),
            claims=(
                Claim("One DisGeNET disease row produces one disease-to-gene edge."),
            ),
        ),
    ),
)

"""DIS-GEN edge."""

from ekatlas import (
    Array,
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    PropertySlot,
    Purpose,
    property,
)

from project.graph.disease.node import DiseaseNode
from project.graph.gene.node import GeneNode


class DiseaseGeneEdge(Edge[DiseaseNode, GeneNode]):

    options = EdgeOptions(
        name="disease_gene",
        annotations=(EdgeLabel("DIS-GEN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a DIS-GEN edge as the graph's assertion that a gene is associated with a disease, for a consumer assembling a cross-domain connection through disease and gene.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from disease to gene."),
                Claim("Its relation is one of: ASSOCIATED_WITH."),
                Claim("The assertion is symmetric between the two endpoints."),

            ),
        ),
    )

    relation: PropertySlot[str] = property(
        meaning=Meaning(
            claims=(Claim("The published relation, chosen from the source assertions."),),
        ),
    )
    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that directly or indirectly asserted the edge."),),
        ),
    )

"""PHE-GEN edge."""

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

from project.graph.phenotype.node import PhenotypeNode
from project.graph.gene.node import GeneNode


class PhenotypeGeneEdge(Edge[PhenotypeNode, GeneNode]):

    options = EdgeOptions(
        name="phenotype_gene",
        annotations=(EdgeLabel("PHE-GEN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a PHE-GEN edge as the graph's assertion that a gene is associated with a phenotype, for a consumer assembling a cross-domain connection through phenotype and gene.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from phenotype to gene."),
                Claim("Its relation is one of: ASSOCIATED_WITH."),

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

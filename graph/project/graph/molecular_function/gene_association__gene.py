"""MFN-GEN edge."""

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

from project.graph.molecular_function.node import MolecularFunctionNode
from project.graph.gene.node import GeneNode


class MolecularFunctionGeneEdge(Edge[MolecularFunctionNode, GeneNode]):

    options = EdgeOptions(
        name="molecular_function_gene",
        annotations=(EdgeLabel("MFN-GEN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a MFN-GEN edge as the graph's assertion that a gene has a molecular function, for a consumer assembling a cross-domain connection through molecular_function and gene.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from molecular_function to gene."),
                Claim("Its relation is one of: INTERACTS_WITH."),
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

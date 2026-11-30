"""EXP-DIS edge."""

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

from project.graph.exposure.node import ExposureNode
from project.graph.disease.node import DiseaseNode


class ExposureDiseaseEdge(Edge[ExposureNode, DiseaseNode]):

    options = EdgeOptions(
        name="exposure_disease",
        annotations=(EdgeLabel("EXP-DIS"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a EXP-DIS edge as the graph's assertion that a disease is linked to an exposure, for a consumer assembling a cross-domain connection through exposure and disease.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from exposure to disease."),
                Claim("Its relation is one of: LINKED_TO."),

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

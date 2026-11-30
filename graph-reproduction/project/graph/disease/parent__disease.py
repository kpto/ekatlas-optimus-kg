"""DIS-DIS edge."""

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
from project.graph.disease.node import DiseaseNode


class DiseaseDiseaseEdge(Edge[DiseaseNode, DiseaseNode]):

    options = EdgeOptions(
        name="disease_disease",
        annotations=(EdgeLabel("DIS-DIS"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a DIS-DIS edge as the graph's assertion that one disease is a parent of another, for a consumer assembling a cross-domain connection through disease and disease.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("This is a classification within one ontology, not a cross-domain association, and it is not a containment relation."),

                ),
            ),
            claims=(
                Claim("The edge runs from disease to disease."),
                Claim("Its relation is one of: PARENT."),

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

    relation_assertions: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("Every source-relation assertion the collapse kept, as 'source|relation'."),),
        ),
    )
    relation_conflict: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(Claim("True when the asserted relations include two members of one mutually-exclusive group."),),
        ),
    )

    undirected: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(Claim("Whether the recovered direction treats the connection as symmetric."),),
        ),
    )

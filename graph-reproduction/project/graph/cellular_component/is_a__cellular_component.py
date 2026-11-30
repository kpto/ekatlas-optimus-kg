"""CCO-CCO edge."""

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

from project.graph.cellular_component.node import CellularComponentNode
from project.graph.cellular_component.node import CellularComponentNode


class CellularComponentCellularComponentEdge(Edge[CellularComponentNode, CellularComponentNode]):

    options = EdgeOptions(
        name="cellular_component_cellular_component",
        annotations=(EdgeLabel("CCO-CCO"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a CCO-CCO edge as the graph's assertion that one cellular component is a kind of another, for a consumer assembling a cross-domain connection through cellular_component and cellular_component.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("This is a classification within one ontology, not a cross-domain association, and it is not a containment relation."),

                ),
            ),
            claims=(
                Claim("The edge runs from cellular_component to cellular_component."),
                Claim("Its relation is one of: IS_A."),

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

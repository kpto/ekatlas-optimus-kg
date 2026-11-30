"""BPO-BPO edge."""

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

from project.graph.biological_process.node import BiologicalProcessNode
from project.graph.biological_process.node import BiologicalProcessNode


class BiologicalProcessBiologicalProcessEdge(Edge[BiologicalProcessNode, BiologicalProcessNode]):

    options = EdgeOptions(
        name="biological_process_biological_process",
        annotations=(EdgeLabel("BPO-BPO"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a BPO-BPO edge as the graph's assertion that one biological process is a kind of another, for a consumer assembling a cross-domain connection through biological_process and biological_process.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("This is a classification within one ontology, not a cross-domain association, and it is not a containment relation."),

                ),
            ),
            claims=(
                Claim("The edge runs from biological_process to biological_process."),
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

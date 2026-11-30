"""EXP-BPO edge."""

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
from project.graph.biological_process.node import BiologicalProcessNode


class ExposureBiologicalProcessEdge(Edge[ExposureNode, BiologicalProcessNode]):

    options = EdgeOptions(
        name="exposure_biological_process",
        annotations=(EdgeLabel("EXP-BPO"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a EXP-BPO edge as the graph's assertion that an exposure is associated with a biological process, for a consumer assembling a cross-domain connection through exposure and biological_process.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from exposure to biological_process."),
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

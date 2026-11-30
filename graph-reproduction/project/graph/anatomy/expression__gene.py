"""ANA-GEN edge."""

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

from project.graph.anatomy.node import AnatomyNode
from project.graph.gene.node import GeneNode


class AnatomyGeneEdge(Edge[AnatomyNode, GeneNode]):

    options = EdgeOptions(
        name="anatomy_gene",
        annotations=(EdgeLabel("ANA-GEN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a ANA-GEN edge as the graph's assertion that a gene is expressed, or not expressed, in an anatomical entity, for a consumer assembling a cross-domain connection through anatomy and gene.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from anatomy to gene."),
                Claim("Its relation is one of: EXPRESSION_PRESENT, EXPRESSION_ABSENT."),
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
    call_quality: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The Bgee call quality the source states."),)),
    )
    expression_rank: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The Bgee expression rank the source states."),)),
    )


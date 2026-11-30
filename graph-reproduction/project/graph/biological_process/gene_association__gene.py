"""BPO-GEN edge."""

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
from project.graph.gene.node import GeneNode


class BiologicalProcessGeneEdge(Edge[BiologicalProcessNode, GeneNode]):

    options = EdgeOptions(
        name="biological_process_gene",
        annotations=(EdgeLabel("BPO-GEN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a BPO-GEN edge as the graph's assertion that a gene participates in a biological process, for a consumer assembling a cross-domain connection through biological_process and gene.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from biological_process to gene."),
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
    evidence: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The GO evidence code the annotation states."),)),
    )
    gene_product: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The gene product the annotation names."),)),
    )
    eco_ids: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The ECO id the annotation states."),)),
    )


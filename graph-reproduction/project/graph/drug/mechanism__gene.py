"""DRG-GEN edge."""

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

from project.graph.drug.node import DrugNode
from project.graph.gene.node import GeneNode


class DrugGeneEdge(Edge[DrugNode, GeneNode]):

    options = EdgeOptions(
        name="drug_gene",
        annotations=(EdgeLabel("DRG-GEN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a DRG-GEN edge as the graph's assertion that a drug has a mechanism of action on a gene, for a consumer assembling a cross-domain connection through drug and gene.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("The contributing sources may assert mutually exclusive relations; the edge keeps one deterministic representative and records the disagreement as evidence, not as a second edge."),

                ),
            ),
            claims=(
                Claim("The edge runs from drug to gene."),
                Claim("Its relation is one of: ACTIVATOR, AGONIST, ANTAGONIST, INHIBITOR, MODULATOR, SUBSTRATE, TARGET."),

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
            claims=(Claim("Every source-relation assertion the collapse kept."),),
        ),
    )
    relation_conflict: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(Claim("True when the kept relations are mutually exclusive."),),
        ),
    )

    undirected: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(Claim("Whether the recovered direction treats the connection as symmetric."),),
        ),
    )
    mechanisms_of_action: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The mechanism-of-action text the source states."),)),
    )
    source_ids: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(Claim("The evidence identifiers the source states for the mechanism."),),
        ),
    )
    source_urls: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(Claim("The evidence URLs the source states for the mechanism."),),
        ),
    )


"""DRG-BPO edge."""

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
from project.graph.biological_process.node import BiologicalProcessNode


class DrugBiologicalProcessEdge(Edge[DrugNode, BiologicalProcessNode]):

    options = EdgeOptions(
        name="drug_biological_process",
        annotations=(EdgeLabel("DRG-BPO"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a DRG-BPO edge as the graph's assertion that a drug is indicated for a biological process, for a consumer assembling a cross-domain connection through drug and biological_process.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from drug to biological_process."),
                Claim("Its relation is one of: INDICATION."),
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
    reference_ids: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(
            claims=(Claim("The evidence identifiers the source states for the indication."),),
        ),
    )
    highest_clinical_trial_phase: PropertySlot[float | None] = property(
        meaning=Meaning(
            claims=(Claim("The highest clinical-trial phase the source states for the indication."),),
        ),
    )

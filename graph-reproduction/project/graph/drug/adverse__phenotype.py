"""DRG-PHE edge."""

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
from project.graph.phenotype.node import PhenotypeNode


class DrugPhenotypeEdge(Edge[DrugNode, PhenotypeNode]):

    options = EdgeOptions(
        name="drug_phenotype",
        annotations=(EdgeLabel("DRG-PHE"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a DRG-PHE edge as the graph's assertion that a drug is associated with, indicated for, contraindicated for, or reported to cause a phenotype, for a consumer assembling a cross-domain connection through drug and phenotype.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("The contributing sources may assert mutually exclusive relations; the edge keeps one deterministic representative and records the disagreement as evidence, not as a second edge."),

                ),
            ),
            claims=(
                Claim("The edge runs from drug to phenotype."),
                Claim("Its relation is one of: ADVERSE_DRUG_REACTION, ASSOCIATED_WITH, CONTRAINDICATION, INDICATION, OFF_LABEL_USE."),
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

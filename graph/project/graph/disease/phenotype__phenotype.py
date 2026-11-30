"""DIS-PHE edge."""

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
from project.graph.phenotype.node import PhenotypeNode


class DiseasePhenotypeEdge(Edge[DiseaseNode, PhenotypeNode]):

    options = EdgeOptions(
        name="disease_phenotype",
        annotations=(EdgeLabel("DIS-PHE"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a DIS-PHE edge as the graph's assertion that a phenotype is present in a disease, for a consumer assembling a cross-domain connection through disease and phenotype.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("The contributing sources may assert mutually exclusive relations; the edge keeps one deterministic representative and records the disagreement as evidence, not as a second edge."),

                ),
            ),
            claims=(
                Claim("The edge runs from disease to phenotype."),
                Claim("Its relation is one of: PHENOTYPE_PRESENT, PHENOTYPE_ABSENT."),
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

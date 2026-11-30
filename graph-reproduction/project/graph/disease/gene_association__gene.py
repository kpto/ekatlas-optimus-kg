"""DIS-GEN edge."""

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
from project.graph.gene.node import GeneNode


class DiseaseGeneEdge(Edge[DiseaseNode, GeneNode]):

    options = EdgeOptions(
        name="disease_gene",
        annotations=(EdgeLabel("DIS-GEN"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a DIS-GEN edge as the graph's assertion that a gene is associated with a disease, for a consumer assembling a cross-domain connection through disease and gene.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from disease to gene."),
                Claim("Its relation is one of: ASSOCIATED_WITH."),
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
    evidence_score: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The aggregate evidence score the source states."),)),
    )
    evidence_count: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The number of evidence strings the source states."),)),
    )
    disease_specificity_index: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The disease specificity index the source states."),)),
    )
    disease_pleiotropy_index: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The disease pleiotropy index the source states."),)),
    )
    evidence_index: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The evidence index the source states."),)),
    )
    disgenet_score: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The curated association score the source states."),)),
    )
    year_initial: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The first year the association was reported."),)),
    )
    year_final: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The last year the association was reported."),)),
    )
    number_of_pmids: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The number of supporting PubMed records."),)),
    )
    number_of_snps: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The number of supporting SNPs."),)),
    )

"""gene record."""

from ekatlas import (
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class GeneNode(Node):

    options = NodeOptions(
        name="gene",
        meaning=Meaning(
            purpose=Purpose(
                "Use a gene record as the molecular entity a consumer traverses to when following disease, drug or pathway connections.",
                limitations=(Limitation("Genes reached only through an NCBI identifier that could not be crosswalked to Ensembl remain under that identifier."),),
            ),
            claims=(Claim("A gene record is identified by an Ensembl gene identifier, with NCBI and UniProt cross-references where the sources provide them."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The gene symbol as the contributing source writes it."),)),
    )

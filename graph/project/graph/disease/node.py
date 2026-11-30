"""disease record."""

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


class DiseaseNode(Node):

    options = NodeOptions(
        name="disease",
        meaning=Meaning(
            purpose=Purpose(
                "Use a disease record as the clinical entity a consumer traverses to when following gene, drug, phenotype or exposure connections.",
                limitations=(Limitation("Two diseases that share a name are distinct records; a name is not identity."),),
            ),
            claims=(Claim("A disease record is identified by an ontology CURIE, preferring MONDO."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The disease label as the contributing source writes it."),)),
    )

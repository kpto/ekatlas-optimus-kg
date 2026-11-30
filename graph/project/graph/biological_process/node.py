"""biological_process record."""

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


class BiologicalProcessNode(Node):

    options = NodeOptions(
        name="biological_process",
        meaning=Meaning(
            purpose=Purpose(
                "Use a biological-process record as the process a consumer traverses to when following gene or exposure connections.",
                limitations=(Limitation("The process hierarchy is a classification, not a temporal sequence."),),
            ),
            claims=(Claim("A biological-process record is identified by a Gene Ontology term in the process namespace."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The process label as the contributing source writes it."),)),
    )

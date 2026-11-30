"""anatomy record."""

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


class AnatomyNode(Node):

    options = NodeOptions(
        name="anatomy",
        meaning=Meaning(
            purpose=Purpose(
                "Use an anatomy record as the tissue a consumer traverses to when following expression connections.",
                limitations=(Limitation("An anatomy record carries no expression evidence by itself; the evidence is on the edge."),),
            ),
            claims=(Claim("An anatomy record is identified by a UBERON or CL term."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The anatomy label as the contributing source writes it."),)),
    )

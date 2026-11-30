"""cellular_component record."""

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


class CellularComponentNode(Node):

    options = NodeOptions(
        name="cellular_component",
        meaning=Meaning(
            purpose=Purpose(
                "Use a cellular-component record as the location a consumer traverses to when following gene or exposure connections.",
                limitations=(Limitation("Localization is asserted at the granularity the source states; it is not a resolved structure."),),
            ),
            claims=(Claim("A cellular-component record is identified by a Gene Ontology term in the component namespace."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The cellular-component label as the contributing source writes it."),)),
    )

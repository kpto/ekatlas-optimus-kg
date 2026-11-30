"""pathway record."""

from ekatlas import (
    Array,
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class PathwayNode(Node):

    options = NodeOptions(
        name="pathway",
        meaning=Meaning(
            purpose=Purpose(
                "Use a pathway record as the process a consumer traverses to when following gene connections.",
                limitations=(Limitation("A pathway membership is a curated grouping, not a physical complex."),),
            ),
            claims=(Claim("A pathway record is identified by a Reactome stable identifier."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The pathway label as the contributing source writes it."),)),
    )

    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that contributed the record."),),
        ),
    )
    species: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The species the source states."),)),
    )

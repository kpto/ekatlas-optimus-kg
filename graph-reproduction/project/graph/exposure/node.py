"""exposure record."""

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


class ExposureNode(Node):

    options = NodeOptions(
        name="exposure",
        meaning=Meaning(
            purpose=Purpose(
                "Use an exposure record as the environmental factor a consumer traverses to when following gene, disease or GO connections.",
                limitations=(Limitation("An exposure is a stressor category, not a measured dose."),),
            ),
            claims=(Claim("An exposure record is identified by a MeSH descriptor."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The exposure name as the contributing source writes it."),)),
    )

    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that contributed the record."),),
        ),
    )
    source_categories: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The stressor source category the source states."),)),
    )
    source_details: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The stressor source details the source states."),)),
    )

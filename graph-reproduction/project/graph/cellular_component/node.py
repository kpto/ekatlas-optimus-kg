"""cellular_component record."""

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

    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that contributed the record."),),
        ),
    )
    definition: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The class definition the source states."),)),
    )
    xrefs: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The cross-references the source states."),)),
    )
    synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The synonym labels the source states."),)),
    )
    ontology: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The ontology or namespace the source states."),)),
    )

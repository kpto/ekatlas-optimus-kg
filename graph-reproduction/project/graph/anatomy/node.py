"""anatomy record."""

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
        meaning=Meaning(claims=(Claim("The ontology the identifier namespace states."),)),
    )

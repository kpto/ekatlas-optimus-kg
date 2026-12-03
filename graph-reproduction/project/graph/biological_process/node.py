"""biological_process record."""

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
    code: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The process code the source states."),)),
    )
    obsolete_terms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The obsolete terms the source states."),)),
    )
    obsolete_xrefs: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The obsolete cross-references the source states."),)),
    )

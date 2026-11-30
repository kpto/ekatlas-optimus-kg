"""molecular_function record."""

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


class MolecularFunctionNode(Node):

    options = NodeOptions(
        name="molecular_function",
        meaning=Meaning(
            purpose=Purpose(
                "Use a molecular-function record as the activity a consumer traverses to when following gene or exposure connections.",
                limitations=(Limitation("A function term describes a capability, not a measured activity in a context."),),
            ),
            claims=(Claim("A molecular-function record is identified by a Gene Ontology term in the function namespace."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The molecular-function label as the contributing source writes it."),)),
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

"""phenotype record."""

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


class PhenotypeNode(Node):

    options = NodeOptions(
        name="phenotype",
        meaning=Meaning(
            purpose=Purpose(
                "Use a phenotype record as the observable feature a consumer traverses to when following disease or drug connections.",
                limitations=(Limitation("HPO and MedDRA terms remain separate records; they are not merged by meaning."),),
            ),
            claims=(Claim("A phenotype record is identified by an HPO or MedDRA term."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The phenotype label as the contributing source writes it."),)),
    )

    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that contributed the record."),),
        ),
    )
    description: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The description the source states."),)),
    )
    xrefs: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The cross-references the source states."),)),
    )
    ontology: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The ontology or namespace the source states."),)),
    )
    exact_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The exact synonyms the source states."),)),
    )
    related_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The related synonyms the source states."),)),
    )
    narrow_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The narrow synonyms the source states."),)),
    )
    broad_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The broad synonyms the source states."),)),
    )

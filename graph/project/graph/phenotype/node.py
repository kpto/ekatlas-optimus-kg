"""phenotype record."""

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

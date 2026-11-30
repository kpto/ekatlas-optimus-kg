"""drug record."""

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


class DrugNode(Node):

    options = NodeOptions(
        name="drug",
        meaning=Meaning(
            purpose=Purpose(
                "Use a drug record as the pharmacological entity a consumer traverses to when following disease, gene or phenotype connections.",
                limitations=(Limitation("The same molecule may appear under more than one identifier when its sources do not crosswalk."),),
            ),
            claims=(Claim("A drug record is identified by a ChEMBL, DrugBank or RxNorm ingredient identifier."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The drug name as the contributing source writes it."),)),
    )

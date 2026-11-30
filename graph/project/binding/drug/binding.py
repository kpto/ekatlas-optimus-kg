"""Bind the Open Targets molecules to the drug record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.drug.node import DrugNode
from project.relation.source.ot_drug_molecules import OpenTargetsMolecules


drug_binding = node_binding(
    target=DrugNode,
    rows=OpenTargetsMolecules.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=DrugNode(name=row.name),
    ),
    name="opentargets_drug",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_molecules relation fulfils the drug record use as the "
                "pharmacological entity a consumer traverses to: each "
                "ot_drug_molecules row supplies one drug node keyed by its ChEMBL "
                "identifier, covering every molecule the platform lists, and a row "
                "with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "Its key is a ChEMBL id; a DrugBank or RxNorm ingredient "
                        "the other drug connections name remains a separate record."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets molecule row produces one drug node."),),
        ),
    ),
)

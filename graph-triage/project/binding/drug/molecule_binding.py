"""Bind the Open Targets molecule rows to the drug record."""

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
from project.relation.source.open_targets_drugs import OpenTargetsDrugs


molecule_binding = node_binding(
    target=DrugNode,
    rows=OpenTargetsDrugs.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=DrugNode(name=row.name),
    ),
    name="open_targets_drug",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The open_targets_drugs relation fulfils the drug record use as the "
                "molecule the analyst starts from: each open_targets_drugs row "
                "supplies one drug node keyed by its ChEMBL identifier, covering "
                "every molecule the file names, and a row with a blank identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "Its key is the ChEMBL identifier, so a drug named only by "
                        "RxNorm is a separate node."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets molecule row produces one drug node."),),
        ),
    ),
)

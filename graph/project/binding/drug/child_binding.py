"""Bind the Open Targets molecule children to the drug record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)
from ekatlas.kernel import STR, NullableType

from project.graph.drug.node import DrugNode
from project.relation.derived.ot_drug_parent_edges.relation import (
    OpenTargetsDrugParentEdges,
)


opentargets_drug_child_binding = node_binding(
    target=DrugNode,
    rows=OpenTargetsDrugParentEdges.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.child_id,
        properties=DrugNode(
            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="opentargets_drug_child",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_parent_edges relation fulfils the drug record use as "
                "the child form a consumer traverses to: each ot_drug_parent_edges "
                "row supplies one drug node keyed by its child ChEMBL identifier, "
                "covering every child the parent states.",
                limitations=(
                    Limitation(
                        "A child identifier the molecule register omits has no "
                        "stated name, so the label is absent; this record exists so "
                        "a drug-drug edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One parent-child row produces one child drug node."),),
        ),
    ),
)

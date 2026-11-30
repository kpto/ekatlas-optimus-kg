"""Bind the Open Targets molecule parents to the drug-drug edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.drug.interaction__drug import DrugDrugEdge
from project.relation.derived.ot_drug_parent_edges.relation import (
    OpenTargetsDrugParentEdges,
)


drug_drug_binding = edge_binding(
    target=DrugDrugEdge,
    rows=OpenTargetsDrugParentEdges.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.parent_id.alter_rows().drop_null().append("::DRG-DRG::").append(
            row.child_id
        ),
        source_build_key=row.parent_id.alter_rows().drop_null(),
        target_build_key=row.child_id,
        properties=DrugDrugEdge(
            relation=value_expression("PARENT"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets:PARENT"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="opentargets_drug_drug",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_parent_edges relation fulfils the DRG-DRG use as the "
                "structural link a consumer follows from a parent molecule to a "
                "child form: each ot_drug_parent_edges row supplies one "
                "drug-to-drug edge keyed by the parent and child ChEMBL "
                "identifiers, covering every child the platform states.",
                limitations=(
                    Limitation(
                        "The relation groups forms of one molecule; it is not a "
                        "pharmacodynamic interaction between different drugs."
                    ),
                ),
            ),
            claims=(Claim("One parent row produces one drug-to-drug edge."),),
        ),
    ),
)

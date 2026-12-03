"""Bind the Open Targets process branch to the biological-process record."""

from ekatlas import (
    value_expression,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from ekatlas.kernel import ArrayType, NullableType, STR

from project.graph.biological_process.node import BiologicalProcessNode
from project.relation.derived.ot_disease_process_branch.relation import (
    OpenTargetsDiseaseProcessBranch,
)


opentargets_biological_process_binding = node_binding(
    target=BiologicalProcessNode,
    rows=OpenTargetsDiseaseProcessBranch.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id,
        properties=BiologicalProcessNode(
            definition=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            code=row.code,
            obsolete_terms=row.obsolete_terms,
            obsolete_xrefs=row.obsolete_xrefs,
            sources=value_expression(["open_targets"]),
name=value_expression(None, logical_type=NullableType(STR))),
    ),
    name="opentargets_biological_process",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_disease_process_branch relation fulfils the biological-process "
                "record use as the process a consumer traverses to: each "
                "ot_disease_process_branch row supplies one biological-process node "
                "keyed by the GO CURIE it denotes, carrying the code and obsolete "
                "keys the platform states for that concept; the label and definition "
                "come from the ontology term the same key names.",
                limitations=(
                    Limitation(
                        "The platform states no process label or definition in this "
                        "branch, so those remain with the ontology term; this row "
                        "exists so the platform's code and obsolete keys reach the "
                        "record."
                    ),
                ),
            ),
            claims=(Claim("One process-branch row produces one process node."),),
        ),
    ),
)

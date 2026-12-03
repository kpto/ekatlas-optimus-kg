"""Bind the Open Targets disease parents to the disease-disease edge."""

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

from project.graph.disease.parent__disease import DiseaseDiseaseEdge
from project.relation.derived.ot_disease_disease_parent_edges.relation import (
    OpenTargetsDiseaseDiseaseParentEdges,
)


disease_disease_binding = edge_binding(
    target=DiseaseDiseaseEdge,
    rows=OpenTargetsDiseaseDiseaseParentEdges.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.parent_id.append("::DIS-DIS::").append(
            row.disease_id.alter_rows().drop_null()
        ),
        source_build_key=row.parent_id,
        target_build_key=row.disease_id.alter_rows().drop_null(),
        properties=DiseaseDiseaseEdge(
            relation=value_expression("PARENT"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="opentargets_disease_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_disease_disease_parent_edges relation fulfils the DIS-DIS "
                "use as the classification a consumer follows from a disease to "
                "its parent: each ot_disease_disease_parent_edges row supplies one "
                "disease-to-disease edge keyed by the parent and child "
                "identifiers, covering every parent the platform states for a "
                "disease concept.",
                limitations=(
                    Limitation(
                        "The edge is a classification within the disease ontology, "
                        "not a cross-domain association and not a containment."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets parent row produces one disease-to-disease edge."),),
        ),
    ),
)

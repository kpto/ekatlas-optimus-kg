"""Bind the Reactome relations to the pathway-pathway edge."""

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

from project.graph.pathway.parent__pathway import PathwayPathwayEdge
from project.relation.source.reactome_relations import ReactomeRelations


pathway_pathway_binding = edge_binding(
    target=PathwayPathwayEdge,
    rows=ReactomeRelations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.parent_id.alter_rows().drop_null().append("::PWY-PWY::").append(
            row.child_id.alter_rows().drop_null()
        ),
        source_build_key=row.parent_id.alter_rows().drop_null(),
        target_build_key=row.child_id.alter_rows().drop_null(),
        properties=PathwayPathwayEdge(
            relation=value_expression("PARENT"),
            sources=value_expression(["reactome"]),
            relation_assertions=value_expression(["reactome"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="reactome_pathway_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The reactome_relations relation fulfils the PWY-PWY use as the "
                "containment a consumer follows from a pathway to its child: each "
                "reactome_relations row supplies one pathway-to-pathway edge keyed "
                "by the parent and child stable identifiers, covering every "
                "hierarchy assertion the file states.",
                limitations=(
                    Limitation(
                        "The edge is Reactome's containment tree, not a temporal "
                        "or causal order."
                    ),
                ),
            ),
            claims=(Claim("One Reactome relation row produces one pathway-to-pathway edge."),),
        ),
    ),
)

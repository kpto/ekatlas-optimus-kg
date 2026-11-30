"""Bind the Uberon is_a edges to the anatomy-anatomy edge."""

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

from project.graph.anatomy.parent__anatomy import AnatomyAnatomyEdge
from project.relation.source.uberon_relations import UberonRelations


anatomy_anatomy_binding = edge_binding(
    target=AnatomyAnatomyEdge,
    rows=UberonRelations.row_source().where(
        lambda row: row.pred.alter_rows().drop_null().equals("is_a")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.obj.alter_rows().drop_null().append("::ANA-ANA::").append(
            row.subject.alter_rows().drop_null()
        ),
        source_build_key=row.obj.alter_rows().drop_null(),
        target_build_key=row.subject.alter_rows().drop_null(),
        properties=AnatomyAnatomyEdge(
            relation=value_expression("PARENT"),
            sources=value_expression(["uberon"]),
            relation_assertions=value_expression(["uberon"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="uberon_anatomy_anatomy",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uberon_relations relation fulfils the ANA-ANA use as the "
                "classification a consumer follows from an anatomical entity to its "
                "parent: each uberon_relations is_a row supplies one anatomy-to-"
                "anatomy edge keyed by the child and parent identifiers, covering "
                "every is_a assertion the view states.",
                limitations=(
                    Limitation(
                        "Only is_a assertions are carried; part_of and other "
                        "relations the view states are not a parent edge."
                    ),
                ),
            ),
            claims=(Claim("One Uberon is_a row produces one anatomy-to-anatomy edge."),),
        ),
    ),
)

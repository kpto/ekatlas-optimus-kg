"""Bind the Bgee expression calls to the anatomy-gene edge."""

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

from project.graph.anatomy.expression__gene import AnatomyGeneEdge
from project.relation.source.bgee_expression import BgeeExpression


anatomy_gene_binding = edge_binding(
    target=AnatomyGeneEdge,
    rows=BgeeExpression.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.anatomy_id.alter_rows().drop_null().append("::ANA-GEN::").append(
            row.gene_id.alter_rows().drop_null()
        ),
        source_build_key=row.anatomy_id.alter_rows().drop_null(),
        target_build_key=row.gene_id.alter_rows().drop_null(),
        properties=AnatomyGeneEdge(
            call_quality=row.call_quality,
            expression_rank=row.expression_rank,
            relation=row.expression.alter_rows().drop_null()
            .replace("present", "EXPRESSION_PRESENT")
            .replace("absent", "EXPRESSION_ABSENT"),
            sources=value_expression(["bgee"]),
            relation_assertions=value_expression(["bgee"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="bgee_anatomy_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The bgee_expression relation fulfils the ANA-GEN use as the "
                "cross-domain link a consumer follows from an anatomical entity to "
                "a gene: each bgee_expression row supplies one anatomy-to-gene edge "
                "keyed by the anatomy and gene identifiers, covering every "
                "expression call the file states, with the relation stating whether "
                "the call is present or absent.",
                limitations=(
                    Limitation(
                        "The relation states the integrated call, not the "
                        "underlying measurement or its confidence."
                    ),
                ),
            ),
            claims=(Claim("One Bgee expression row produces one anatomy-to-gene edge."),),
        ),
    ),
)

"""Bind the Open Targets target pathways to the pathway record."""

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

from ekatlas.kernel import NullableType, STR

from project.graph.pathway.node import PathwayNode
from project.relation.derived.ot_gene_pathways.relation import (
    OpenTargetsGenePathways,
)


opentargets_pathway_binding = node_binding(
    target=PathwayNode,
    rows=OpenTargetsGenePathways.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.pathways.extract(
            lambda pathway: pathway.pathway_id
        ).alter_rows().drop_null(),
        properties=PathwayNode(
            species=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["open_targets"]),

            name=row.pathways.extract(lambda pathway: pathway.pathway)
        ),
    ),
    name="opentargets_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_gene_pathways relation fulfils the pathway record use as "
                "the process a consumer traverses to: each ot_gene_pathways row "
                "supplies one pathway node keyed by its Reactome identifier, "
                "covering every pathway membership the platform states.",
                limitations=(
                    Limitation(
                        "This binding covers the Reactome identifiers the pathway "
                        "register omits; it exists so a pathway-gene edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One membership row produces one pathway node."),),
        ),
    ),
)

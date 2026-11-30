"""Bind the Reactome pathway memberships to the pathway-gene edge."""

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

from project.graph.pathway.gene_association__gene import PathwayGeneEdge
from project.relation.derived.ot_gene_pathways.relation import (
    OpenTargetsGenePathways,
)


pathway_gene_binding = edge_binding(
    target=PathwayGeneEdge,
    rows=OpenTargetsGenePathways.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.pathways.extract(lambda pathway: pathway.pathway_id)
        .alter_rows().drop_null().append("::PWY-GEN::").append(
            row.id.alter_rows().drop_null()
        ),
        source_build_key=row.pathways.extract(lambda pathway: pathway.pathway_id)
        .alter_rows().drop_null(),
        target_build_key=row.id.alter_rows().drop_null(),
        properties=PathwayGeneEdge(
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="opentargets_pathway_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_gene_pathways relation fulfils the PWY-GEN use as the "
                "cross-domain link a consumer follows from a pathway to a gene: "
                "each ot_gene_pathways row supplies one pathway-to-gene edge keyed "
                "by the Reactome and Ensembl identifiers, covering every pathway "
                "membership the platform states.",
                limitations=(
                    Limitation(
                        "A membership is a curated grouping the platform states, "
                        "not a physical complex."
                    ),
                ),
            ),
            claims=(Claim("One pathway-membership row produces one pathway-to-gene edge."),),
        ),
    ),
)

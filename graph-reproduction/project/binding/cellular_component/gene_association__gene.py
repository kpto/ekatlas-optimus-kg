"""Bind the GO component annotations to the cellular-component-gene edge."""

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

from project.graph.cellular_component.gene_association__gene import (
    CellularComponentGeneEdge,
)
from project.relation.derived.ot_gene_go_annotations.relation import (
    OpenTargetsGeneGoAnnotations,
)


cellular_component_gene_binding = edge_binding(
    target=CellularComponentGeneEdge,
    rows=OpenTargetsGeneGoAnnotations.row_source().where(
        lambda row: row.go.extract(lambda annotation: annotation.aspect)
        .alter_rows().drop_null().equals("C")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.go.extract(lambda annotation: annotation.id)
        .alter_rows().drop_null().append("::CCO-GEN::").append(
            row.id.alter_rows().drop_null()
        ),
        source_build_key=row.go.extract(lambda annotation: annotation.id)
        .alter_rows().drop_null(),
        target_build_key=row.id.alter_rows().drop_null(),
        properties=CellularComponentGeneEdge(
            evidence=row.go.extract(lambda annotation: annotation.evidence),
            gene_product=row.go.extract(lambda annotation: annotation.gene_product),
            eco_ids=row.go.extract(lambda annotation: annotation.eco_id),
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="opentargets_cellular_component_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_gene_go_annotations relation fulfils the CCO-GEN use as "
                "the cross-domain link a consumer follows from a cellular component "
                "to a gene: each ot_gene_go_annotations row in the component aspect "
                "supplies one component-to-gene edge keyed by the GO and Ensembl "
                "identifiers, covering every component annotation the platform "
                "states.",
                limitations=(
                    Limitation(
                        "Localization is asserted at the granularity of the "
                        "annotated term, not a resolved structure."
                    ),
                ),
            ),
            claims=(Claim("One component-aspect GO annotation produces one edge."),),
        ),
    ),
)

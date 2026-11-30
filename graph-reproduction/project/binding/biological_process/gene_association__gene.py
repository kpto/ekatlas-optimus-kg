"""Bind the GO process annotations to the biological-process-gene edge."""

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

from project.graph.biological_process.gene_association__gene import (
    BiologicalProcessGeneEdge,
)
from project.relation.derived.ot_gene_go_annotations.relation import (
    OpenTargetsGeneGoAnnotations,
)


biological_process_gene_binding = edge_binding(
    target=BiologicalProcessGeneEdge,
    rows=OpenTargetsGeneGoAnnotations.row_source().where(
        lambda row: row.go.extract(lambda annotation: annotation.aspect)
        .alter_rows().drop_null().equals("P")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.go.extract(lambda annotation: annotation.id)
        .alter_rows().drop_null().append("::BPO-GEN::").append(
            row.id.alter_rows().drop_null()
        ),
        source_build_key=row.go.extract(lambda annotation: annotation.id)
        .alter_rows().drop_null(),
        target_build_key=row.id.alter_rows().drop_null(),
        properties=BiologicalProcessGeneEdge(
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
    name="opentargets_biological_process_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_gene_go_annotations relation fulfils the BPO-GEN use as "
                "the cross-domain link a consumer follows from a biological process "
                "to a gene: each ot_gene_go_annotations row in the process aspect "
                "supplies one process-to-gene edge keyed by the GO and Ensembl "
                "identifiers, covering every process annotation the platform "
                "states.",
                limitations=(
                    Limitation(
                        "The annotation states a term for a gene product; its "
                        "evidence code is not written to the edge."
                    ),
                ),
            ),
            claims=(Claim("One process-aspect GO annotation produces one edge."),),
        ),
    ),
)

"""Bind the GO function annotations to the molecular-function-gene edge."""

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

from project.graph.molecular_function.gene_association__gene import (
    MolecularFunctionGeneEdge,
)
from project.relation.derived.ot_gene_go_annotations.relation import (
    OpenTargetsGeneGoAnnotations,
)


molecular_function_gene_binding = edge_binding(
    target=MolecularFunctionGeneEdge,
    rows=OpenTargetsGeneGoAnnotations.row_source().where(
        lambda row: row.go.extract(lambda annotation: annotation.aspect)
        .alter_rows().drop_null().equals("F")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.go.extract(lambda annotation: annotation.id)
        .alter_rows().drop_null().append("::MFN-GEN::").append(
            row.id.alter_rows().drop_null()
        ),
        source_build_key=row.go.extract(lambda annotation: annotation.id)
        .alter_rows().drop_null(),
        target_build_key=row.id.alter_rows().drop_null(),
        properties=MolecularFunctionGeneEdge(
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
    name="opentargets_molecular_function_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_gene_go_annotations relation fulfils the MFN-GEN use as "
                "the cross-domain link a consumer follows from a molecular function "
                "to a gene: each ot_gene_go_annotations row in the function aspect "
                "supplies one function-to-gene edge keyed by the GO and Ensembl "
                "identifiers, covering every function annotation the platform "
                "states.",
                limitations=(
                    Limitation(
                        "The annotation states a capability of a gene product, not "
                        "a measured activity."
                    ),
                ),
            ),
            claims=(Claim("One function-aspect GO annotation produces one edge."),),
        ),
    ),
)

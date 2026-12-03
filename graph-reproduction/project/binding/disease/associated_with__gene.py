"""Bind the Open Targets associations to the disease-gene edge."""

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

from ekatlas.kernel import NullableType, STR

from project.graph.disease.gene_association__gene import DiseaseGeneEdge
from project.relation.derived.ot_disease_gene_associations.relation import (
    OpenTargetsDiseaseGeneAssociations,
)


opentargets_disease_gene_binding = edge_binding(
    target=DiseaseGeneEdge,
    rows=OpenTargetsDiseaseGeneAssociations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.alter_rows().drop_null().append("::DIS-GEN::").append(
            row.target_id.alter_rows().drop_null()
        ),
        source_build_key=row.disease_id.alter_rows().drop_null(),
        target_build_key=row.target_id.alter_rows().drop_null(),
        properties=DiseaseGeneEdge(
            evidence_score=row.score.to_string(),
            evidence_count=row.evidence_count.to_string(),
            disease_specificity_index=value_expression(None, logical_type=NullableType(STR)),
            disease_pleiotropy_index=value_expression(None, logical_type=NullableType(STR)),
            evidence_index=value_expression(None, logical_type=NullableType(STR)),
            disgenet_score=value_expression(None, logical_type=NullableType(STR)),
            year_initial=value_expression(None, logical_type=NullableType(STR)),
            year_final=value_expression(None, logical_type=NullableType(STR)),
            number_of_pmids=value_expression(None, logical_type=NullableType(STR)),
            number_of_snps=value_expression(None, logical_type=NullableType(STR)),
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="opentargets_disease_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_disease_gene_associations relation fulfils the DIS-GEN use "
                "as a second, independent cross-domain link from a disease to a "
                "gene: each ot_disease_gene_associations row supplies one "
                "disease-to-gene edge keyed by the disease and Ensembl target "
                "identifiers, covering every aggregate association whose disease is "
                "a disease concept.",
                limitations=(
                    Limitation(
                        "The Open Targets score is not written to the edge; its "
                        "Ensembl target and Open Targets disease keys meet the "
                        "canonical record only through the declared crosswalks."
                    ),
                ),
            ),
            claims=(
                Claim("One Open Targets association row produces one disease-to-gene edge."),
            ),
        ),
    ),
)

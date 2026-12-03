"""Bind the Open Targets phenotype associations to the phenotype-gene edge."""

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

from project.graph.phenotype.gene_association__gene import PhenotypeGeneEdge
from project.relation.derived.ot_phenotype_gene_associations.relation import (
    OpenTargetsPhenotypeGeneAssociations,
)


opentargets_phenotype_gene_binding = edge_binding(
    target=PhenotypeGeneEdge,
    rows=OpenTargetsPhenotypeGeneAssociations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.phenotype_id.append("::PHE-GEN::").append(
            row.target_id.alter_rows().drop_null()
        ),
        source_build_key=row.phenotype_id,
        target_build_key=row.target_id.alter_rows().drop_null(),
        properties=PhenotypeGeneEdge(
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
            undirected=value_expression(False),
        ),
    ),
    name="opentargets_phenotype_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_phenotype_gene_associations relation fulfils the PHE-GEN "
                "use as a second, independent cross-domain link from a phenotype to "
                "a gene: each ot_phenotype_gene_associations row supplies one "
                "phenotype-to-gene edge keyed by the HPO and Ensembl identifiers, "
                "covering every aggregate association whose disease the platform "
                "states as a phenotype.",
                limitations=(
                    Limitation(
                        "The platform's score is its own aggregate evidence, not "
                        "comparable with another source's score, and its Ensembl "
                        "target and HPO keys meet the canonical record only through "
                        "the declared crosswalks."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One phenotype association row produces one phenotype-to-gene "
                    "edge."
                ),
            ),
        ),
    ),
)

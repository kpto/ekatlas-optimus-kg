"""Bind the DisGeNET phenotype rows to the phenotype-gene edge."""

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
from project.relation.derived.disgenet_phenotype_canonical.relation import (
    DisgenetPhenotypeCanonical,
)


phenotype_gene_binding = edge_binding(
    target=PhenotypeGeneEdge,
    rows=DisgenetPhenotypeCanonical.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.append("::PHE-GEN::").append(
            row.gene_id
        ),
        source_build_key=row.disease_id,
        target_build_key=row.gene_id,
        properties=PhenotypeGeneEdge(
            evidence_count=row.nof_pmids,
            disease_specificity_index=row.dsi,
            disease_pleiotropy_index=row.dpi,
            evidence_index=row.ei,
            disgenet_score=row.score,
            year_initial=row.year_initial,
            year_final=row.year_final,
            number_of_pmids=row.nof_pmids,
            number_of_snps=row.nof_snps,
            evidence_score=row.score,
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["disgenet"]),
            relation_assertions=value_expression(["disgenet"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="disgenet_phenotype_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_phenotype_canonical relation fulfils the PHE-GEN use "
                "as the cross-domain link a consumer follows from a phenotype to a "
                "gene: each disgenet_phenotype_canonical row supplies one "
                "phenotype-to-gene edge keyed by the HPO or native phenotype "
                "identifier and the canonical gene identifier, covering every "
                "phenotype association the file states.",
                limitations=(
                    Limitation(
                        "The phenotype key is an HPO identifier where the crosswalk "
                        "resolves one and the UMLS identifier otherwise."
                    ),
                ),
            ),
            claims=(
                Claim("One DisGeNET phenotype row produces one phenotype-to-gene edge."),
            ),
        ),
    ),
)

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

from project.graph.phenotype.gene_association__gene import PhenotypeGeneEdge
from project.relation.derived.disgenet_phenotype_associations.relation import (
    DisgenetPhenotypeAssociations,
)


gene_association_binding = edge_binding(
    target=PhenotypeGeneEdge,
    rows=DisgenetPhenotypeAssociations.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.phenotype_id.append("::PHE-GEN::").append(row.gene_id),
        source_build_key=row.phenotype_id,
        target_build_key=row.gene_id,
        properties=PhenotypeGeneEdge(
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["disgenet"]),
        ),
    ),
    name="disgenet_phenotype_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_phenotype_associations relation fulfils the PHE-GEN "
                "support use as the genetic evidence the analyst weighs against a "
                "drug reaction: each disgenet_phenotype_associations row supplies one "
                "phenotype-to-gene edge, keyed by the phenotype and gene "
                "identifiers, covering every association DisGeNET classes as a "
                "phenotype.",
                limitations=(
                    Limitation(
                        "An association is not a mechanism and not a cause."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One disgenet_phenotype_associations row produces one "
                    "phenotype-to-gene edge."
                ),
            ),
        ),
    ),
)

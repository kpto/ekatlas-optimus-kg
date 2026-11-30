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
from project.relation.source.associations import DisgenetAssociations


phenotype_gene_binding = edge_binding(
    target=PhenotypeGeneEdge,
    rows=DisgenetAssociations.row_source().where(
        lambda row: row.disease_type.alter_rows().drop_null().equals("phenotype")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.disease_id.alter_rows().drop_null().append("::PHE-GEN::").append(
            row.gene_id.alter_rows().drop_null()
        ),
        source_build_key=row.disease_id.alter_rows().drop_null(),
        target_build_key=row.gene_id.alter_rows().drop_null(),
        properties=PhenotypeGeneEdge(
            relation=value_expression("ASSOCIATED_WITH"),
            sources=value_expression(["disgenet"]),
        ),
    ),
    name="disgenet_phenotype_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_associations relation fulfils the PHE-GEN use as the "
                "cross-domain link a consumer follows from a phenotype to a gene: "
                "each disgenet_associations row the file types as a phenotype "
                "supplies one phenotype-to-gene edge keyed by the phenotype and "
                "gene identifiers, covering every phenotype association the file "
                "states.",
                limitations=(
                    Limitation(
                        "The phenotype key is the file's UMLS identifier; it is a "
                        "separate record from any HPO or MedDRA phenotype."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET phenotype row produces one phenotype-to-gene edge."),),
        ),
    ),
)

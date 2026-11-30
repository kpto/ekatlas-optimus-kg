"""Bind the DisGeNET phenotype rows to the phenotype record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.phenotype.node import PhenotypeNode
from project.relation.source.associations import DisgenetAssociations


disgenet_phenotype_binding = node_binding(
    target=PhenotypeNode,
    rows=DisgenetAssociations.row_source().where(
        lambda row: row.disease_type.alter_rows().drop_null().equals("phenotype")
    ),
    bind=lambda row: NodeValues(
        build_key=row.disease_id.alter_rows().drop_null(),
        properties=PhenotypeNode(name=row.disease_name),
    ),
    name="disgenet_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_associations relation fulfils the phenotype record "
                "use as the observable feature a consumer traverses to: each "
                "disgenet_associations row the file types as a phenotype supplies "
                "one phenotype node keyed by its UMLS identifier, covering every "
                "phenotype the file names, and a row with a blank identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "Its key is the file's UMLS identifier, a separate space "
                        "from any HPO or MedDRA phenotype; this record exists so a "
                        "phenotype-gene edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET phenotype row produces one phenotype node."),),
        ),
    ),
)

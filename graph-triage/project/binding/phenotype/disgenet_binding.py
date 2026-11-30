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
from project.relation.derived.disgenet_phenotype_associations.relation import (
    DisgenetPhenotypeAssociations,
)


disgenet_binding = node_binding(
    target=PhenotypeNode,
    rows=DisgenetPhenotypeAssociations.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.phenotype_id,
        properties=PhenotypeNode(name=row.phenotype_name),
    ),
    name="disgenet_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_phenotype_associations relation fulfils the phenotype "
                "record use as the observable feature a gene is associated with: "
                "each disgenet_phenotype_associations row supplies one phenotype node "
                "keyed by its UMLS identifier, covering every phenotype DisGeNET "
                "classes as such; a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The boundary between a disease and a phenotype is DisGeNET's "
                        "own classification."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One disgenet_phenotype_associations row produces one phenotype "
                    "node."
                ),
            ),
        ),
    ),
)

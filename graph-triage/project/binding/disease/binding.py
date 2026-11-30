"""Bind the DisGeNET disease rows to the disease record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.disease.node import DiseaseNode
from project.relation.derived.disgenet_disease_associations.relation import (
    DisgenetDiseaseAssociations,
)


disease_binding = node_binding(
    target=DiseaseNode,
    rows=DisgenetDiseaseAssociations.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id,
        properties=DiseaseNode(name=row.disease_name),
    ),
    name="disgenet_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_disease_associations rows of disgenet_associations "
                "fulfil the disease record use as the clinical entity the analyst "
                "compares drug assertions against: each row supplies one disease node "
                "keyed by its UMLS identifier, covering every disease DisGeNET does "
                "not class as a phenotype, and a row with a blank identifier supplies "
                "no node.",
                limitations=(
                    Limitation(
                        "The key is the UMLS identifier DisGeNET states, not yet a "
                        "MONDO identifier a crosswalk would supply."
                    ),
                    Limitation(
                        "DisGeNET's rows it classes as a phenotype supply no disease "
                        "node here."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET disease row produces one disease node."),),
        ),
    ),
)

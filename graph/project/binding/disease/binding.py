"""Bind the DisGeNET rows to the disease record."""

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
from project.relation.source.associations import DisgenetAssociations


disease_binding = node_binding(
    target=DiseaseNode,
    rows=DisgenetAssociations.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id.alter_rows().drop_null(),
        properties=DiseaseNode(name=row.disease_name),
    ),
    name="disgenet_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_associations relation fulfils the disease record use as "
                "the clinical endpoint of a cross-domain connection: each "
                "disgenet_associations row supplies one disease node keyed by its UMLS "
                "identifier, covering every disease the file names, and a row with a "
                "blank disease identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The key is the UMLS identifier DisGeNET states, not yet a "
                        "MONDO identifier a crosswalk would supply."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET row produces one disease node."),),
        ),
    ),
)

"""Bind the Open Targets diseases to the disease record."""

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
from project.relation.source.ot_diseases import OpenTargetsDiseases


opentargets_disease_binding = node_binding(
    target=DiseaseNode,
    rows=OpenTargetsDiseases.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=DiseaseNode(name=row.name),
    ),
    name="opentargets_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_diseases relation fulfils the disease record use as the clinical "
                "endpoint of a cross-domain connection: each ot_diseases row supplies "
                "one disease node keyed by its Open Targets identifier, covering every "
                "disease the platform lists, and a row with a blank identifier supplies "
                "no node.",
                limitations=(
                    Limitation(
                        "Its key is the Open Targets disease id, a different space from "
                        "the UMLS key the DisGeNET binding uses."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets disease row produces one disease node."),),
        ),
    ),
)

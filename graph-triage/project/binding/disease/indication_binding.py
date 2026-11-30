"""Bind the Open Targets indication rows to the disease record."""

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
from project.relation.derived.drug_indications.relation import DrugIndications


indication_binding = node_binding(
    target=DiseaseNode,
    rows=DrugIndications.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id,
        properties=DiseaseNode(name=row.disease_name),
    ),
    name="open_targets_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drug_indications relation fulfils the disease record use as the "
                "clinical entity a drug assertion points at: each drug_indications "
                "row supplies one disease node keyed by the disease identifier Open "
                "Targets states, covering every indicated disease; a row with a blank "
                "identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The key is kept in the ontology namespace Open Targets "
                        "states, such as EFO, MONDO or HP; it is not crosswalked to "
                        "the UMLS key of the DisGeNET disease record."
                    ),
                ),
            ),
            claims=(
                Claim("One drug_indications row produces one disease node."),
            ),
        ),
    ),
)

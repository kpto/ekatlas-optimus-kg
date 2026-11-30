"""Bind the Open Targets indication rows to the drug-disease edge."""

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

from project.graph.drug.indication__disease import DrugDiseaseEdge
from project.relation.derived.drug_indications.relation import DrugIndications


indication_binding = edge_binding(
    target=DrugDiseaseEdge,
    rows=DrugIndications.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.append("::DRG-DIS::").append(row.disease_id),
        source_build_key=row.drug_id,
        target_build_key=row.disease_id,
        properties=DrugDiseaseEdge(
            relation=value_expression("INDICATION"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["INDICATION"]),
            relation_conflict=value_expression(False),
        ),
    ),
    name="open_targets_drug_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drug_indications relation fulfils the DRG-DIS assertion use as "
                "the indication the analyst weighs: each drug_indications row supplies "
                "one drug-to-disease edge, keyed by the ChEMBL and disease "
                "identifiers, covering every indication Open Targets states; a row "
                "with a blank endpoint supplies no edge.",
                limitations=(
                    Limitation(
                        "It records only the INDICATION relation; a contraindication "
                        "or off-label use is not in this source."
                    ),
                    Limitation(
                        "The assertion is Open Targets' own; the graph does not add a "
                        "second source to it."
                    ),
                ),
            ),
            claims=(
                Claim("One drug_indications row produces one drug-to-disease edge."),
                Claim(
                    "The edge carries the INDICATION relation and the open_targets "
                    "source."
                ),
            ),
        ),
    ),
)

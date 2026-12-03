"""Bind the Open Targets indications to the drug-disease edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    STR,
    edge_binding,
    value_expression,
)

from project.graph.drug.indication__disease import DrugDiseaseEdge
from project.relation.derived.ot_drug_disease_indications.relation import (
    OpenTargetsDrugDiseaseIndications,
)


drug_disease_binding = edge_binding(
    target=DrugDiseaseEdge,
    rows=OpenTargetsDrugDiseaseIndications.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.alter_rows().drop_null().append("::DRG-DIS::").append(
            row.indication.extract(lambda indication: indication.disease)
            .alter_rows().drop_null()
        ),
        source_build_key=row.drug_id.alter_rows().drop_null(),
        target_build_key=row.indication.extract(
            lambda indication: indication.disease
        ).alter_rows().drop_null(),
        properties=DrugDiseaseEdge(
            highest_clinical_trial_phase=row.indication.extract(lambda indication: indication.max_phase),
            reference_ids=row.reference_ids,
            structure_id=value_expression(None, logical_type=NullableType(STR)),
            drug_disease_id=value_expression(None, logical_type=NullableType(STR)),
            relation=value_expression("INDICATION"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets:INDICATION"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="opentargets_drug_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_disease_indications relation fulfils the DRG-DIS use as "
                "the cross-domain link a consumer follows from a drug to a disease: "
                "each ot_drug_disease_indications row supplies one drug-to-disease "
                "edge keyed by the ChEMBL and disease identifiers, covering every "
                "indication the platform states whose target is a disease concept.",
                limitations=(
                    Limitation(
                        "The relation states an asserted indication, not an "
                        "approval, and the clinical phase is not written to the "
                        "edge; an indication whose target the platform states as a "
                        "phenotype or process is read by the drug-phenotype or "
                        "drug-process connection."
                    ),
                ),
            ),
            claims=(Claim("One indication row produces one drug-to-disease edge."),),
        ),
    ),
)

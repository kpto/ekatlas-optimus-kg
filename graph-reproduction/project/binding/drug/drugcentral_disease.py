"""Bind the DrugCentral clinical relationships to the drug-disease edge."""

from ekatlas import (
    ArrayType,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    STR,
    FLOAT,
    edge_binding,
    value_expression,
)

from project.graph.drug.indication__disease import DrugDiseaseEdge
from project.relation.derived.drugcentral_drug_diseases.relation import (
    DrugcentralDrugDiseases,
)


drugcentral_drug_disease_binding = edge_binding(
    target=DrugDiseaseEdge,
    rows=DrugcentralDrugDiseases.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.alter_rows().drop_null().append("::DRG-DIS::").append(
            row.disease_id.alter_rows().drop_null()
        ),
        source_build_key=row.drug_id.alter_rows().drop_null(),
        target_build_key=row.disease_id.alter_rows().drop_null(),
        properties=DrugDiseaseEdge(
            highest_clinical_trial_phase=value_expression(
                None, logical_type=NullableType(FLOAT)
            ),
            reference_ids=value_expression(
                None, logical_type=NullableType(ArrayType(STR))
            ),
            structure_id=row.structure_id,
            drug_disease_id=row.drug_disease_id,
            relation=row.relation.alter_rows().drop_null(),
            sources=value_expression(["drugcentral"]),
            relation_assertions=value_expression(["drugcentral"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="drugcentral_drug_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugcentral_drug_diseases relation fulfils the DRG-DIS use as "
                "the cross-domain link a consumer follows from a drug to a disease: "
                "each drugcentral_drug_diseases row supplies one drug-to-disease "
                "edge keyed by the ChEMBL and canonical disease identifiers, "
                "covering every contraindication, indication and off-label "
                "relationship the archive states for a resolved disease and "
                "carrying the archive's structure and relationship identifiers.",
                limitations=(
                    Limitation(
                        "The relation states a source assertion about a use, not an "
                        "approved label; a relationship whose disease the crosswalk "
                        "does not resolve supplies no edge."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One DrugCentral relationship row produces one drug-to-disease "
                    "edge."
                ),
            ),
        ),
    ),
)

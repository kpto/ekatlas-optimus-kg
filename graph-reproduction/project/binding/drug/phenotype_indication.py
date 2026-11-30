"""Bind the HPO-targeted Open Targets indications to the drug-phenotype edge."""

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

from project.graph.drug.adverse__phenotype import DrugPhenotypeEdge
from project.relation.derived.ot_drug_phenotypes.relation import (
    OpenTargetsDrugPhenotypes,
)


drug_phenotype_indication_binding = edge_binding(
    target=DrugPhenotypeEdge,
    rows=OpenTargetsDrugPhenotypes.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.alter_rows().drop_null()
        .append("::DRG-PHE::")
        .append(row.phenotype_id),
        source_build_key=row.drug_id.alter_rows().drop_null(),
        target_build_key=row.phenotype_id,
        properties=DrugPhenotypeEdge(
            reference_ids=row.reference_ids,
            highest_clinical_trial_phase=row.max_phase,
            structure_id=value_expression(None, logical_type=NullableType(STR)),
            drug_disease_id=value_expression(None, logical_type=NullableType(STR)),
            relation=value_expression("INDICATION"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="opentargets_drug_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_phenotypes relation fulfils the DRG-PHE use as the "
                "cross-domain link a consumer follows from a drug to a phenotype: "
                "each ot_drug_phenotypes row supplies one drug-to-phenotype edge "
                "keyed by the ChEMBL and HPO identifiers, covering every indication "
                "whose target is an HPO phenotype and carrying the platform's "
                "reference identifiers and highest clinical phase.",
                limitations=(
                    Limitation(
                        "The relation states an asserted use, not an observed "
                        "adverse reaction."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One HPO-targeted indication row produces one drug-to-phenotype "
                    "edge."
                ),
            ),
        ),
    ),
)

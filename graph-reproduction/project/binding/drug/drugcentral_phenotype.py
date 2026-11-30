"""Bind the DrugCentral clinical relationships to the drug-phenotype edge."""

from ekatlas import (
    ArrayType,
    BindingOptions,
    Claim,
    EdgeValues,
    FLOAT,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    STR,
    edge_binding,
    value_expression,
)

from project.graph.drug.adverse__phenotype import DrugPhenotypeEdge
from project.relation.derived.drugcentral_drug_phenotypes.relation import (
    DrugcentralDrugPhenotypes,
)


drugcentral_drug_phenotype_binding = edge_binding(
    target=DrugPhenotypeEdge,
    rows=DrugcentralDrugPhenotypes.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.alter_rows().drop_null()
        .append("::DRG-PHE::")
        .append(row.phenotype_id.alter_rows().drop_null()),
        source_build_key=row.drug_id.alter_rows().drop_null(),
        target_build_key=row.phenotype_id.alter_rows().drop_null(),
        properties=DrugPhenotypeEdge(
            reference_ids=value_expression(
                None, logical_type=NullableType(ArrayType(STR))
            ),
            highest_clinical_trial_phase=value_expression(
                None, logical_type=NullableType(FLOAT)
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
    name="drugcentral_drug_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugcentral_drug_phenotypes relation fulfils the DRG-PHE use "
                "as the cross-domain link a consumer follows from a drug to a "
                "phenotype: each drugcentral_drug_phenotypes row supplies one "
                "drug-to-phenotype edge keyed by the ChEMBL and HPO identifiers, "
                "covering every contraindication, indication and off-label "
                "relationship the archive states for a resolved phenotype and "
                "carrying the archive's structure and relationship identifiers.",
                limitations=(
                    Limitation(
                        "The relation states a source assertion about a use or risk, "
                        "not an observed adverse outcome; a relationship whose "
                        "concept the HPO crosswalk does not resolve supplies no edge."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One DrugCentral relationship row produces one "
                    "drug-to-phenotype edge."
                ),
            ),
        ),
    ),
)

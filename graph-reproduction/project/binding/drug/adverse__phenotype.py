"""Bind the OnSIDES ingredient-adverse-effect pairs to the drug-phenotype edge."""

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
from project.relation.source.onsides_high_confidence import (
    OnsidesHighConfidence,
)


drug_phenotype_binding = edge_binding(
    target=DrugPhenotypeEdge,
    rows=OnsidesHighConfidence.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.ingredient_id.alter_rows().drop_null()
        .append("::DRG-PHE::").append(
            row.effect_meddra_id.alter_rows().drop_null()
        ),
        source_build_key=row.ingredient_id.alter_rows().drop_null(),
        target_build_key=row.effect_meddra_id.alter_rows().drop_null(),
        properties=DrugPhenotypeEdge(
            reference_ids=value_expression(
                None, logical_type=NullableType(ArrayType(STR))
            ),
            highest_clinical_trial_phase=value_expression(
                None, logical_type=NullableType(FLOAT)
            ),
            structure_id=value_expression(None, logical_type=NullableType(STR)),
            drug_disease_id=value_expression(None, logical_type=NullableType(STR)),
            relation=value_expression("ADVERSE_DRUG_REACTION"),
            sources=value_expression(["onsides"]),
            relation_assertions=value_expression(
                ["onsides:ADVERSE_DRUG_REACTION"]
            ),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="onsides_drug_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The onsides_high_confidence relation fulfils the DRG-PHE use as "
                "the cross-domain link a consumer follows from a drug to an adverse "
                "effect: each onsides_high_confidence row supplies one "
                "drug-to-phenotype edge keyed by the RxNorm ingredient and MedDRA "
                "effect identifiers, covering every high-confidence label "
                "association the file states.",
                limitations=(
                    Limitation(
                        "The drug key is an RxNorm ingredient id, a different space "
                        "from the ChEMBL key the other drug connections use, and the "
                        "relation is a label association, not an observed rate."
                    ),
                ),
            ),
            claims=(Claim("One OnSIDES row produces one drug-to-phenotype edge."),),
        ),
    ),
)

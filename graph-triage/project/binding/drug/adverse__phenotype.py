"""Bind the OnSIDES adverse-effect rows to the drug-phenotype edge."""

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

from project.graph.drug.adverse__phenotype import DrugPhenotypeEdge
from project.relation.source.onsides_adverse_effects import OnsidesAdverseEffects


adverse_binding = edge_binding(
    target=DrugPhenotypeEdge,
    rows=OnsidesAdverseEffects.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.ingredient_id.alter_rows().drop_null().append(
            "::DRG-PHE::"
        ).append(row.effect_meddra_id.alter_rows().drop_null()),
        source_build_key=row.ingredient_id.alter_rows().drop_null(),
        target_build_key=row.effect_meddra_id.alter_rows().drop_null(),
        properties=DrugPhenotypeEdge(
            relation=value_expression("ADVERSE_DRUG_REACTION"),
            sources=value_expression(["onsides"]),
            relation_assertions=value_expression(["ADVERSE_DRUG_REACTION"]),
            relation_conflict=value_expression(False),
        ),
    ),
    name="onsides_drug_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The onsides_adverse_effects relation fulfils the DRG-PHE safety use "
                "as the reported reaction the analyst weighs: each "
                "onsides_adverse_effects row supplies one drug-to-phenotype edge, "
                "keyed by the RxNorm ingredient and MedDRA term identifiers, covering "
                "every high-confidence adverse reaction; a row with a blank endpoint "
                "supplies no edge.",
                limitations=(
                    Limitation(
                        "It records only the ADVERSE_DRUG_REACTION relation; an "
                        "indication or contraindication on a phenotype is not in "
                        "this source."
                    ),
                    Limitation(
                        "The signal is label-derived, not an incidence or a causal "
                        "verdict."
                    ),
                ),
            ),
            claims=(
                Claim("One onsides_adverse_effects row produces one edge."),
                Claim(
                    "The edge carries the ADVERSE_DRUG_REACTION relation and the "
                    "onsides source."
                ),
            ),
        ),
    ),
)

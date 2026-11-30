"""Bind the Open Targets mechanism targets to the drug-gene edge."""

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

from project.graph.drug.mechanism__gene import DrugGeneEdge
from project.relation.derived.ot_drug_mechanism_targets.relation import (
    OpenTargetsDrugMechanismTargets,
)


drug_gene_binding = edge_binding(
    target=DrugGeneEdge,
    rows=OpenTargetsDrugMechanismTargets.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.append("::DRG-GEN::").append(
            row.gene_id
        ),
        source_build_key=row.drug_id,
        target_build_key=row.gene_id,
        properties=DrugGeneEdge(
            mechanisms_of_action=row.mechanism_of_action,
            source_ids=row.source_ids,
            source_urls=row.source_urls,
            relation=row.action_type.alter_rows().drop_null(),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="opentargets_drug_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_mechanism_targets relation fulfils the DRG-GEN use as "
                "the cross-domain link a consumer follows from a drug to a gene: "
                "each ot_drug_mechanism_targets row supplies one drug-to-gene edge "
                "keyed by the ChEMBL and Ensembl identifiers, covering every "
                "mechanism assertion whose action type the connection names.",
                limitations=(
                    Limitation(
                        "The relation states an asserted mechanism, not a measured "
                        "potency, and action types outside the connection's set are "
                        "not published."
                    ),
                ),
            ),
            claims=(Claim("One mechanism-target row produces one drug-to-gene edge."),),
        ),
    ),
)

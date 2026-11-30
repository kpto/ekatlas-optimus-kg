"""Bind the Open Targets mechanism rows to the drug-gene edge."""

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
from project.relation.derived.drug_mechanisms.relation import DrugMechanisms


mechanism_binding = edge_binding(
    target=DrugGeneEdge,
    rows=DrugMechanisms.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.append("::DRG-GEN::").append(row.gene_id),
        source_build_key=row.drug_id,
        target_build_key=row.gene_id,
        properties=DrugGeneEdge(
            relation=row.relation,
            sources=value_expression(["open_targets"]),
            relation_assertions=row.relation_assertions,
            relation_conflict=row.relation_conflict,
        ),
    ),
    name="open_targets_drug_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drug_mechanisms relation fulfils the DRG-GEN mechanism use as "
                "the mode of action the analyst reads beside an indication: each "
                "drug_mechanisms row supplies one drug-to-gene edge, keyed by the "
                "ChEMBL and Ensembl identifiers, covering every mechanism Open "
                "Targets states; a row with a blank endpoint supplies no edge.",
                limitations=(
                    Limitation(
                        "The relation value is one representative action type "
                        "Open Targets states; the other action types for the pair are "
                        "kept in the assertions, not as parallel edges."
                    ),
                    Limitation(
                        "A mechanism is a mode of action, not an efficacy result."
                    ),
                ),
            ),
            claims=(
                Claim("One drug_mechanisms row produces one drug-to-gene edge."),
                Claim(
                    "The edge carries the representative action type, every "
                    "assertion, the conflict flag and the open_targets source."
                ),
            ),
        ),
    ),
)

"""Bind the Open Targets process indications to the drug-process edge."""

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

from project.graph.drug.biological_process_indication__biological_process import (
    DrugBiologicalProcessEdge,
)
from project.relation.derived.ot_drug_indication_processes.relation import (
    OpenTargetsDrugProcesses,
)


drug_biological_process_binding = edge_binding(
    target=DrugBiologicalProcessEdge,
    rows=OpenTargetsDrugProcesses.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.drug_id.alter_rows().drop_null().append("::DRG-BPO::").append(
            row.indication.extract(lambda indication: indication.disease)
            .alter_rows().drop_null().replace("GO_", "GO:")
        ),
        source_build_key=row.drug_id.alter_rows().drop_null(),
        target_build_key=row.indication.extract(
            lambda indication: indication.disease
        ).alter_rows().drop_null().replace("GO_", "GO:"),
        properties=DrugBiologicalProcessEdge(
            reference_ids=row.reference_ids,
            highest_clinical_trial_phase=row.max_phase,
            relation=value_expression("INDICATION"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="opentargets_drug_biological_process",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_indication_processes relation fulfils the DRG-BPO use "
                "as the cross-domain link a consumer follows from a drug to a "
                "physiological process: each ot_drug_indication_processes row "
                "supplies one drug-to-process edge keyed by the ChEMBL and GO "
                "identifiers, covering every indication whose target is a process.",
                limitations=(
                    Limitation(
                        "The relation states an asserted indication of a process, "
                        "not a measured effect on it."
                    ),
                ),
            ),
            claims=(Claim("One process-indication row produces one drug-to-process edge."),),
        ),
    ),
)

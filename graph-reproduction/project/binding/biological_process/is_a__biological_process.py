"""Bind the GO process is_a edges to the biological-process-process edge."""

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

from project.graph.biological_process.is_a__biological_process import (
    BiologicalProcessBiologicalProcessEdge,
)
from project.relation.derived.go_is_a_edges.relation import GoIsAEdges


biological_process_biological_process_binding = edge_binding(
    target=BiologicalProcessBiologicalProcessEdge,
    rows=GoIsAEdges.row_source().where(
        lambda row: row.namespace.alter_rows().drop_null()
        .equals("biological_process")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.subject.alter_rows().drop_null().append("::BPO-BPO::").append(
            row.obj.alter_rows().drop_null()
        ),
        source_build_key=row.subject.alter_rows().drop_null(),
        target_build_key=row.obj.alter_rows().drop_null(),
        properties=BiologicalProcessBiologicalProcessEdge(
            relation=value_expression("IS_A"),
            sources=value_expression(["go"]),
            relation_assertions=value_expression(["go"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="go_biological_process_biological_process",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_is_a_edges relation fulfils the BPO-BPO use as the "
                "classification a consumer follows from a process to a broader "
                "process: each go_is_a_edges row in the process namespace supplies "
                "one process-to-process edge keyed by the child and parent GO "
                "identifiers, covering every is_a assertion the ontology states.",
                limitations=(
                    Limitation(
                        "The edge is a classification within one ontology, not a "
                        "temporal or causal order."
                    ),
                ),
            ),
            claims=(Claim("One process is_a edge produces one process-to-process edge."),),
        ),
    ),
)

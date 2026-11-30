"""Bind the PrimeKG exposure-process edges to the exposure-process edge."""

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

from project.expression.go_curie import go_curie
from project.graph.exposure.biological_process_association__biological_process import (
    ExposureBiologicalProcessEdge,
)
from project.relation.source.prime_kg_edges import PrimeKgEdges


exposure_biological_process_binding = edge_binding(
    target=ExposureBiologicalProcessEdge,
    rows=PrimeKgEdges.row_source().where(
        lambda row: row.relation.alter_rows().drop_null()
        .equals("exposure_bioprocess")
    ).where(
        lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.x_id.alter_rows().drop_null().append("::EXP-BPO::").append(
            row.y_id.alter_rows().drop_null().custom_op(go_curie)
        ),
        source_build_key=row.x_id.alter_rows().drop_null(),
        target_build_key=row.y_id.alter_rows().drop_null().custom_op(go_curie),
        properties=ExposureBiologicalProcessEdge(
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["prime_kg"]),
            relation_assertions=value_expression(["prime_kg"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="prime_kg_exposure_biological_process",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_edges relation fulfils the EXP-BPO use as the "
                "cross-domain link a consumer follows from an exposure to a "
                "biological process: each prime_kg_edges exposure_bioprocess row "
                "supplies one exposure-to-process edge keyed by the MeSH stressor "
                "and a GO term identifier recovered from the file's term number, "
                "covering every exposure-process interaction the file states.",
                limitations=(
                    Limitation(
                        "The GO identifier is recovered from the file's unpadded "
                        "term number; an identifier that is not a GO number would "
                        "be mis-spelled and is not guarded here."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-process row produces one edge."),),
        ),
    ),
)

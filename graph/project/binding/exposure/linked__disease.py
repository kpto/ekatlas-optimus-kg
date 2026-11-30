"""Bind the CTD exposure events to the exposure-disease edge."""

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

from project.graph.exposure.linked__disease import ExposureDiseaseEdge
from project.relation.source.ctd_exposure_events import CtdExposureEvents


exposure_disease_binding = edge_binding(
    target=ExposureDiseaseEdge,
    rows=CtdExposureEvents.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.stressor_id.alter_rows().drop_null().append("::EXP-DIS::").append(
            row.disease_id.alter_rows().drop_null()
        ),
        source_build_key=row.stressor_id.alter_rows().drop_null(),
        target_build_key=row.disease_id.alter_rows().drop_null(),
        properties=ExposureDiseaseEdge(
            relation=value_expression("LINKED_TO"),
            sources=value_expression(["ctd"]),
        ),
    ),
    name="ctd_exposure_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_exposure_events relation fulfils the EXP-DIS use as the "
                "cross-domain link a consumer follows from an exposure to a "
                "disease: each ctd_exposure_events row that states a disease "
                "supplies one exposure-to-disease edge keyed by the MeSH stressor "
                "and disease identifiers, covering every event the file links.",
                limitations=(
                    Limitation(
                        "An event links a stressor category to a disease outcome "
                        "in a study; it is not a measured individual dose and it is "
                        "not a causal claim. An event with no stated disease "
                        "supplies no edge."
                    ),
                ),
            ),
            claims=(Claim("One CTD event row with a disease produces one exposure-to-disease edge."),),
        ),
    ),
)

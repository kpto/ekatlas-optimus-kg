"""Bind the CTD exposure stressors to the exposure record."""

from ekatlas import (
    value_expression,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.exposure.node import ExposureNode
from project.relation.source.ctd_exposure_events import CtdExposureEvents


exposure_binding = node_binding(
    target=ExposureNode,
    rows=CtdExposureEvents.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.stressor_id.alter_rows().drop_null(),
        properties=ExposureNode(
            source_categories=row.source_categories,
            source_details=row.source_details,
            sources=value_expression(["ctd"]),
name=row.stressor_name),
    ),
    name="ctd_exposure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_exposure_events relation fulfils the exposure record use "
                "as the environmental factor a consumer traverses to: each "
                "ctd_exposure_events row supplies one exposure node keyed by its "
                "MeSH stressor identifier, covering every stressor the file names, "
                "and a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "An exposure is a stressor category the study names, not a "
                        "measured dose for an individual."
                    ),
                ),
            ),
            claims=(Claim("One CTD exposure event row produces one exposure node."),),
        ),
    ),
)

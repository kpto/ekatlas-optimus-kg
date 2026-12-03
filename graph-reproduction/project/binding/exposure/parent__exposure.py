"""Bind the CTD exposure-stressor rows to the exposure-exposure edge."""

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

from project.graph.exposure.parent__exposure import ExposureExposureEdge
from project.relation.derived.ctd_exposure_exposure.relation import (
    CtdExposureExposure,
)


exposure_exposure_binding = edge_binding(
    target=ExposureExposureEdge,
    rows=CtdExposureExposure.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.stressor_id.alter_rows().drop_null().append("::EXP-EXP::").append(
            row.related_stressor_id
        ),
        source_build_key=row.stressor_id.alter_rows().drop_null(),
        target_build_key=row.related_stressor_id,
        properties=ExposureExposureEdge(
            evidence_count=row.evidence_count,
            number_of_receptors=row.number_of_receptors,
            receptors=row.receptors,
            receptor_notes=row.receptor_notes,
            smoking_statuses=row.smoking_statuses,
            age_entries=row.age,
            age_range_values=row.age_range_values,
            age_mean_values=row.age_mean_values,
            age_median_values=row.age_median_values,
            age_point_values=row.age_point_values,
            age_open_range_values=row.age_open_range_values,
            sexes=row.sexes,
            races=row.races,
            methods=row.methods,
            detection_limit=row.detection_limit,
            detection_limit_uom=row.detection_limit_uom,
            detection_frequency=row.detection_frequency,
            mediums=row.mediums,
            assay_notes=row.assay_notes,
            study_countries=row.study_countries,
            states_or_provinces=row.states_or_provinces,
            city_town_region_areas=row.city_town_region_areas,
            exposure_event_notes=row.exposure_event_notes,
            outcome_relationships=row.outcome_relationships,
            exposure_outcome_notes=row.exposure_outcome_notes,
            references=row.references,
            associated_study_titles=row.associated_study_titles,
            enrollment_start_years=row.enrollment_start_years,
            enrollment_end_years=row.enrollment_end_years,
            study_factors=row.study_factors,
            relation=value_expression("PARENT"),
            sources=value_expression(["ctd"]),
            relation_assertions=value_expression(["ctd"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="ctd_exposure_exposure",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_exposure_exposure relation fulfils the EXP-EXP use as the "
                "classification a consumer follows from an exposure to another "
                "exposure: each ctd_exposure_exposure row supplies one "
                "exposure-to-exposure edge keyed by the MeSH stressor and the MeSH "
                "identifier of the marker the event names, covering every event "
                "whose measured marker is itself a named stressor.",
                limitations=(
                    Limitation(
                        "The edge records that one study measured a marker that is "
                        "another named stressor; it is not an asserted taxonomy "
                        "relation, and its direction is the event's stressor to its "
                        "marker rather than a canonical parent-to-child order."
                    ),
                ),
            ),
            claims=(Claim("One CTD event whose marker is a named stressor produces one exposure-to-exposure edge."),),
        ),
    ),
)

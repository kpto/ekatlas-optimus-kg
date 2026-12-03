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
from project.relation.derived.ctd_age_buckets.relation import CtdAgeBuckets


exposure_disease_binding = edge_binding(
    target=ExposureDiseaseEdge,
    rows=CtdAgeBuckets.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.stressor_id.alter_rows().drop_null().append("::EXP-DIS::").append(
            row.disease_id.alter_rows().drop_null()
        ),
        source_build_key=row.stressor_id.alter_rows().drop_null(),
        target_build_key=row.disease_id.alter_rows().drop_null(),
        properties=ExposureDiseaseEdge(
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
            relation=value_expression("LINKED_TO"),
            sources=value_expression(["ctd", "mondo"]),
            relation_assertions=value_expression(["ctd", "mondo"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="ctd_exposure_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_age_buckets relation fulfils the EXP-DIS use as the "
                "cross-domain link a consumer follows from an exposure to a "
                "disease: each ctd_age_buckets row supplies one exposure-to-disease "
                "edge keyed by the MeSH stressor and the disease class the "
                "ontology's MeSH cross-reference denotes, covering every event the "
                "file links to a crosswalked disease and stating the age bucket its "
                "qualifier names.",
                limitations=(
                    Limitation(
                        "An event links a stressor category to a disease outcome in "
                        "a study; it is not a measured individual dose and it is not "
                        "a causal claim. An event whose disease the crosswalk does "
                        "not resolve supplies no edge."
                    ),
                ),
            ),
            claims=(Claim("One CTD event row with a resolved disease produces one exposure-to-disease edge."),),
        ),
    ),
)

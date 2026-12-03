"""Bind the CTD exposure-component rows to the exposure-component edge."""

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

from project.graph.exposure.cellular_component_association__cellular_component import (
    ExposureCellularComponentEdge,
)
from project.relation.derived.ctd_go_terms.relation import CtdGoTerms


exposure_cellular_component_binding = edge_binding(
    target=ExposureCellularComponentEdge,
    rows=CtdGoTerms.row_source().where(
        lambda row: row.go_namespace.alter_rows().drop_null()
        .equals("cellular_component")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.stressor_id.alter_rows().drop_null().append("::EXP-CCO::").append(
            row.go_id.alter_rows().drop_null()
        ),
        source_build_key=row.stressor_id.alter_rows().drop_null(),
        target_build_key=row.go_id.alter_rows().drop_null(),
        properties=ExposureCellularComponentEdge(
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
            relation=value_expression("INTERACTS_WITH"),
            sources=value_expression(["ctd", "go"]),
            relation_assertions=value_expression(["ctd"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="ctd_exposure_cellular_component",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_go_terms relation fulfils the EXP-CCO use as the "
                "cross-domain link a consumer follows from an exposure to a "
                "cellular component: each ctd_go_terms row in the component "
                "namespace supplies one exposure-to-component edge keyed by the "
                "MeSH stressor and the Gene Ontology class identifier, covering "
                "every event whose stated phenotype the ontology names as a "
                "component, and an event whose phenotype another vocabulary states "
                "supplies no edge.",
                limitations=(
                    Limitation(
                        "The edge states a study associated the stressor with the "
                        "class as its outcome; it is not a mechanism and the class "
                        "is not asserted to be a measured localization."
                    ),
                ),
            ),
            claims=(Claim("One CTD event with a component-namespace GO phenotype produces one edge."),),
        ),
    ),
)

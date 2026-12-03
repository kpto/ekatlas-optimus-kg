"""Bind the CTD exposure-gene rows to the exposure-gene edge."""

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

from project.graph.exposure.gene_association__gene import ExposureGeneEdge
from project.relation.derived.ctd_exposure_gene.relation import CtdExposureGene


exposure_gene_binding = edge_binding(
    target=ExposureGeneEdge,
    rows=CtdExposureGene.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.stressor_id.alter_rows().drop_null().append("::EXP-GEN::").append(
            row.gene_id.alter_rows().drop_null()
        ),
        source_build_key=row.stressor_id.alter_rows().drop_null(),
        target_build_key=row.gene_id.alter_rows().drop_null(),
        properties=ExposureGeneEdge(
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
            sources=value_expression(["ctd", "open_targets"]),
            relation_assertions=value_expression(["ctd"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="ctd_exposure_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_exposure_gene relation fulfils the EXP-GEN use as the "
                "cross-domain link a consumer follows from an exposure to a gene: "
                "each ctd_exposure_gene row supplies one exposure-to-gene edge keyed "
                "by the MeSH stressor and the canonical gene identifier, covering "
                "every event whose measured marker is the gene's approved symbol, "
                "and an event whose marker the register does not name supplies no "
                "edge.",
                limitations=(
                    Limitation(
                        "The edge states a study measured that marker alongside that "
                        "stressor; it is not a dose-response and not a receptor "
                        "identity, and the gene is resolved by symbol equality."
                    ),
                ),
            ),
            claims=(Claim("One CTD event with a resolved gene marker produces one exposure-to-gene edge."),),
        ),
    ),
)

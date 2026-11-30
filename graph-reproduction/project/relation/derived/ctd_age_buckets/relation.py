"""Each canonical exposure event with the age bucket its qualifier names."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.expression.age_bucket import age_bucket
from project.relation.derived.ctd_canonical.relation import CtdCanonical

rows = CtdCanonical.row_source()


class CtdAgeBuckets(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ctd_age_buckets",
        contract=Contract(
            definition=Definition(
                grain="one row per exposure event and resolved disease",
                identity=("stressor_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each canonical exposure event's stated age as the one "
                    "bucket its qualifier and value shape name, so a consumer can "
                    "select events by the age group a study enrolled without "
                    "re-parsing the source.",
                    limitations=(
                        Limitation(
                            "The bucket keeps the source's number and its stated "
                            "time unit; it is not converted to days or years, so "
                            "values stated in different units are not comparable "
                            "in magnitude."
                        ),
                        Limitation(
                            "A qualifier, value shape or missing time unit the rule "
                            "does not name leaves every bucket absent; no value is "
                            "inferred from free text."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one canonical exposure event with at most one "
                        "age bucket populated."
                    ),
                    Claim(
                        "A mean, average or geometric-mean qualifier states a mean "
                        "value; a median qualifier a median value; two numeric "
                        "bounds a range; a comparison bound an open range; and a "
                        "bare unqualified number a point estimate."
                    ),
                ),
            ),
        ),
    )

    stressor_id = computed_field(
        rows.shape.stressor_id,
        definition=FieldDefinition("The MeSH stressor identifier."),
        meaning=Omitted,
    )
    stressor_name = computed_field(
        rows.shape.stressor_name,
        definition=FieldDefinition("The stressor name."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id,
        definition=FieldDefinition("The canonical disease identifier."),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.disease_name,
        definition=FieldDefinition("The disease name CTD states."),
        meaning=Omitted,
    )
    phenotype_id = computed_field(
        rows.shape.phenotype_id,
        definition=FieldDefinition("The phenotype identifier CTD states."),
        meaning=Omitted,
    )
    phenotype_name = computed_field(
        rows.shape.phenotype_name,
        definition=FieldDefinition("The phenotype name CTD states."),
        meaning=Omitted,
    )
    anatomy = computed_field(
        rows.shape.anatomy,
        definition=FieldDefinition("The anatomy term the study states."),
        meaning=Omitted,
    )
    evidence_count = computed_field(
        rows.shape.evidence_count,
        definition=FieldDefinition("The number of stressor samples the event states."),
        meaning=Omitted,
    )
    number_of_receptors = computed_field(
        rows.shape.number_of_receptors,
        definition=FieldDefinition("The number of receptors the event states."),
        meaning=Omitted,
    )
    receptors = computed_field(
        rows.shape.receptors,
        definition=FieldDefinition("The receptors the event names."),
        meaning=Omitted,
    )
    receptor_notes = computed_field(
        rows.shape.receptor_notes,
        definition=FieldDefinition("The receptor notes the event states."),
        meaning=Omitted,
    )
    smoking_statuses = computed_field(
        rows.shape.smoking_statuses,
        definition=FieldDefinition("The smoking status the study states."),
        meaning=Omitted,
    )
    age = computed_field(
        rows.shape.age,
        definition=FieldDefinition("The age value the study states."),
        meaning=Omitted,
    )
    age_units_of_measurement = computed_field(
        rows.shape.age_units_of_measurement,
        definition=FieldDefinition("The time unit the study states for the age."),
        meaning=Omitted,
    )
    age_qualifier = computed_field(
        rows.shape.age_qualifier,
        definition=FieldDefinition("The age qualifier the study states."),
        meaning=Omitted,
    )
    age_range_values = computed_field(
        age_bucket(
            rows.shape.age,
            rows.shape.age_qualifier,
            rows.shape.age_units_of_measurement,
            bucket="range",
        ),
        definition=FieldDefinition(
            "The age value the study states, when it is a bounded range."
        ),
        meaning=Omitted,
    )
    age_mean_values = computed_field(
        age_bucket(
            rows.shape.age,
            rows.shape.age_qualifier,
            rows.shape.age_units_of_measurement,
            bucket="mean",
        ),
        definition=FieldDefinition(
            "The age value the study states, when its qualifier is a mean, "
            "average or geometric mean."
        ),
        meaning=Omitted,
    )
    age_median_values = computed_field(
        age_bucket(
            rows.shape.age,
            rows.shape.age_qualifier,
            rows.shape.age_units_of_measurement,
            bucket="median",
        ),
        definition=FieldDefinition(
            "The age value the study states, when its qualifier is a median."
        ),
        meaning=Omitted,
    )
    age_point_values = computed_field(
        age_bucket(
            rows.shape.age,
            rows.shape.age_qualifier,
            rows.shape.age_units_of_measurement,
            bucket="point",
        ),
        definition=FieldDefinition(
            "The age value the study states, when it is a bare number with no "
            "qualifier."
        ),
        meaning=Omitted,
    )
    age_open_range_values = computed_field(
        age_bucket(
            rows.shape.age,
            rows.shape.age_qualifier,
            rows.shape.age_units_of_measurement,
            bucket="open_range",
        ),
        definition=FieldDefinition(
            "The age value the study states, when it is an open-ended comparison "
            "bound."
        ),
        meaning=Omitted,
    )
    sexes = computed_field(
        rows.shape.sexes,
        definition=FieldDefinition("The sex the study states."),
        meaning=Omitted,
    )
    races = computed_field(
        rows.shape.races,
        definition=FieldDefinition("The race the study states."),
        meaning=Omitted,
    )
    methods = computed_field(
        rows.shape.methods,
        definition=FieldDefinition("The methods the study states."),
        meaning=Omitted,
    )
    detection_limit = computed_field(
        rows.shape.detection_limit,
        definition=FieldDefinition("The detection limit the study states."),
        meaning=Omitted,
    )
    detection_limit_uom = computed_field(
        rows.shape.detection_limit_uom,
        definition=FieldDefinition("The detection-limit unit the study states."),
        meaning=Omitted,
    )
    detection_frequency = computed_field(
        rows.shape.detection_frequency,
        definition=FieldDefinition("The detection frequency the study states."),
        meaning=Omitted,
    )
    mediums = computed_field(
        rows.shape.mediums,
        definition=FieldDefinition("The medium the study states."),
        meaning=Omitted,
    )
    assay_notes = computed_field(
        rows.shape.assay_notes,
        definition=FieldDefinition("The assay notes the study states."),
        meaning=Omitted,
    )
    study_countries = computed_field(
        rows.shape.study_countries,
        definition=FieldDefinition("The study countries the event states."),
        meaning=Omitted,
    )
    states_or_provinces = computed_field(
        rows.shape.states_or_provinces,
        definition=FieldDefinition("The state or province the event states."),
        meaning=Omitted,
    )
    city_town_region_areas = computed_field(
        rows.shape.city_town_region_areas,
        definition=FieldDefinition("The city, town or region the event states."),
        meaning=Omitted,
    )
    exposure_event_notes = computed_field(
        rows.shape.exposure_event_notes,
        definition=FieldDefinition("The exposure-event notes the event states."),
        meaning=Omitted,
    )
    outcome_relationships = computed_field(
        rows.shape.outcome_relationships,
        definition=FieldDefinition("The outcome relationship the event states."),
        meaning=Omitted,
    )
    exposure_outcome_notes = computed_field(
        rows.shape.exposure_outcome_notes,
        definition=FieldDefinition("The exposure-outcome notes the event states."),
        meaning=Omitted,
    )
    references = computed_field(
        rows.shape.references,
        definition=FieldDefinition("The reference the event cites."),
        meaning=Omitted,
    )
    associated_study_titles = computed_field(
        rows.shape.associated_study_titles,
        definition=FieldDefinition("The associated study titles the event states."),
        meaning=Omitted,
    )
    enrollment_start_years = computed_field(
        rows.shape.enrollment_start_years,
        definition=FieldDefinition("The enrollment start year the event states."),
        meaning=Omitted,
    )
    enrollment_end_years = computed_field(
        rows.shape.enrollment_end_years,
        definition=FieldDefinition("The enrollment end year the event states."),
        meaning=Omitted,
    )
    study_factors = computed_field(
        rows.shape.study_factors,
        definition=FieldDefinition("The study factors the event states."),
        meaning=Omitted,
    )

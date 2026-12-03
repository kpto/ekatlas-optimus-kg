"""One row per exposure event whose stated phenotype is a Gene Ontology class."""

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
from project.relation.source.ctd_exposure_events import CtdExposureEvents
from project.relation.source.go_terms import GoTerms

events = CtdExposureEvents.row_source()
terms = GoTerms.row_source()

rows = events.join(
    terms,
    on=lambda event, term: (event.phenotype_id, term.id),
    how="inner",
)


class CtdGoTerms(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ctd_go_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per exposure event and resolved Gene Ontology class",
                identity=("stressor_id", "go_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each exposure event whose stated phenotype the Gene "
                    "Ontology names as a class, with the class's own namespace, so "
                    "the process, component and function records can each be "
                    "selected without re-deriving the namespace.",
                    limitations=(
                        Limitation(
                            "The stated phenotype is a class only where the "
                            "identifier equals a stated Gene Ontology identifier; "
                            "an event whose phenotype is another vocabulary supplies "
                            "no row here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one exposure event whose stated phenotype "
                        "identifier equals a Gene Ontology class identifier."
                    ),
                ),
            ),
        ),
    )

    stressor_id = computed_field(
        rows.shape.left.extract(lambda event: event.stressor_id),
        definition=FieldDefinition("The MeSH stressor identifier."),
        meaning=Omitted,
    )
    stressor_name = computed_field(
        rows.shape.left.extract(lambda event: event.stressor_name),
        definition=FieldDefinition("The stressor name."),
        meaning=Omitted,
    )
    go_id = computed_field(
        rows.shape.right.extract(lambda term: term.id),
        definition=FieldDefinition("The Gene Ontology class CURIE."),
        meaning=Omitted,
    )
    go_namespace = computed_field(
        rows.shape.right.extract(lambda term: term.namespace),
        definition=FieldDefinition(
            "The class namespace the ontology states: process, component or "
            "function."
        ),
        meaning=Omitted,
    )
    go_name = computed_field(
        rows.shape.right.extract(lambda term: term.label),
        definition=FieldDefinition("The class label the ontology states."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.left.extract(lambda event: event.disease_id),
        definition=FieldDefinition("The MeSH disease identifier, where stated."),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.left.extract(lambda event: event.disease_name),
        definition=FieldDefinition("The disease name, where stated."),
        meaning=Omitted,
    )
    phenotype_id = computed_field(
        rows.shape.left.extract(lambda event: event.phenotype_id),
        definition=FieldDefinition("The phenotype identifier, where stated."),
        meaning=Omitted,
    )
    phenotype_name = computed_field(
        rows.shape.left.extract(lambda event: event.phenotype_name),
        definition=FieldDefinition("The phenotype name, where stated."),
        meaning=Omitted,
    )
    anatomy = computed_field(
        rows.shape.left.extract(lambda event: event.anatomy),
        definition=FieldDefinition("The anatomy term the study states."),
        meaning=Omitted,
    )
    evidence_count = computed_field(
        rows.shape.left.extract(lambda event: event.evidence_count),
        definition=FieldDefinition("The number of stressor samples the event states."),
        meaning=Omitted,
    )
    number_of_receptors = computed_field(
        rows.shape.left.extract(lambda event: event.number_of_receptors),
        definition=FieldDefinition("The number of receptors the event states."),
        meaning=Omitted,
    )
    receptors = computed_field(
        rows.shape.left.extract(lambda event: event.receptors),
        definition=FieldDefinition("The receptors the event names."),
        meaning=Omitted,
    )
    receptor_notes = computed_field(
        rows.shape.left.extract(lambda event: event.receptor_notes),
        definition=FieldDefinition("The receptor notes the event states."),
        meaning=Omitted,
    )
    smoking_statuses = computed_field(
        rows.shape.left.extract(lambda event: event.smoking_statuses),
        definition=FieldDefinition("The smoking status the study states."),
        meaning=Omitted,
    )
    age = computed_field(
        rows.shape.left.extract(lambda event: event.age),
        definition=FieldDefinition("The age value the study states."),
        meaning=Omitted,
    )
    age_units_of_measurement = computed_field(
        rows.shape.left.extract(lambda event: event.age_units_of_measurement),
        definition=FieldDefinition("The time unit the study states for the age."),
        meaning=Omitted,
    )
    age_qualifier = computed_field(
        rows.shape.left.extract(lambda event: event.age_qualifier),
        definition=FieldDefinition("The age qualifier the study states."),
        meaning=Omitted,
    )
    age_range_values = computed_field(
        age_bucket(
            rows.shape.left.extract(lambda event: event.age),
            rows.shape.left.extract(lambda event: event.age_qualifier),
            rows.shape.left.extract(lambda event: event.age_units_of_measurement),
            bucket="range",
        ),
        definition=FieldDefinition(
            "The age value the study states, when it is a bounded range."
        ),
        meaning=Omitted,
    )
    age_mean_values = computed_field(
        age_bucket(
            rows.shape.left.extract(lambda event: event.age),
            rows.shape.left.extract(lambda event: event.age_qualifier),
            rows.shape.left.extract(lambda event: event.age_units_of_measurement),
            bucket="mean",
        ),
        definition=FieldDefinition(
            "The age value the study states, when its qualifier is a mean."
        ),
        meaning=Omitted,
    )
    age_median_values = computed_field(
        age_bucket(
            rows.shape.left.extract(lambda event: event.age),
            rows.shape.left.extract(lambda event: event.age_qualifier),
            rows.shape.left.extract(lambda event: event.age_units_of_measurement),
            bucket="median",
        ),
        definition=FieldDefinition(
            "The age value the study states, when its qualifier is a median."
        ),
        meaning=Omitted,
    )
    age_point_values = computed_field(
        age_bucket(
            rows.shape.left.extract(lambda event: event.age),
            rows.shape.left.extract(lambda event: event.age_qualifier),
            rows.shape.left.extract(lambda event: event.age_units_of_measurement),
            bucket="point",
        ),
        definition=FieldDefinition(
            "The age value the study states, when it is a bare point estimate."
        ),
        meaning=Omitted,
    )
    age_open_range_values = computed_field(
        age_bucket(
            rows.shape.left.extract(lambda event: event.age),
            rows.shape.left.extract(lambda event: event.age_qualifier),
            rows.shape.left.extract(lambda event: event.age_units_of_measurement),
            bucket="open_range",
        ),
        definition=FieldDefinition(
            "The age value the study states, when it is an open comparison bound."
        ),
        meaning=Omitted,
    )
    sexes = computed_field(
        rows.shape.left.extract(lambda event: event.sexes),
        definition=FieldDefinition("The sex the study states."),
        meaning=Omitted,
    )
    races = computed_field(
        rows.shape.left.extract(lambda event: event.races),
        definition=FieldDefinition("The race the study states."),
        meaning=Omitted,
    )
    methods = computed_field(
        rows.shape.left.extract(lambda event: event.methods),
        definition=FieldDefinition("The methods the study states."),
        meaning=Omitted,
    )
    detection_limit = computed_field(
        rows.shape.left.extract(lambda event: event.detection_limit),
        definition=FieldDefinition("The detection limit the study states."),
        meaning=Omitted,
    )
    detection_limit_uom = computed_field(
        rows.shape.left.extract(lambda event: event.detection_limit_uom),
        definition=FieldDefinition("The detection-limit unit the study states."),
        meaning=Omitted,
    )
    detection_frequency = computed_field(
        rows.shape.left.extract(lambda event: event.detection_frequency),
        definition=FieldDefinition("The detection frequency the study states."),
        meaning=Omitted,
    )
    mediums = computed_field(
        rows.shape.left.extract(lambda event: event.mediums),
        definition=FieldDefinition("The medium the study states."),
        meaning=Omitted,
    )
    assay_notes = computed_field(
        rows.shape.left.extract(lambda event: event.assay_notes),
        definition=FieldDefinition("The assay notes the study states."),
        meaning=Omitted,
    )
    study_countries = computed_field(
        rows.shape.left.extract(lambda event: event.study_countries),
        definition=FieldDefinition("The study countries the event states."),
        meaning=Omitted,
    )
    states_or_provinces = computed_field(
        rows.shape.left.extract(lambda event: event.states_or_provinces),
        definition=FieldDefinition("The state or province the event states."),
        meaning=Omitted,
    )
    city_town_region_areas = computed_field(
        rows.shape.left.extract(lambda event: event.city_town_region_areas),
        definition=FieldDefinition("The city, town or region the event states."),
        meaning=Omitted,
    )
    exposure_event_notes = computed_field(
        rows.shape.left.extract(lambda event: event.exposure_event_notes),
        definition=FieldDefinition("The exposure-event notes the event states."),
        meaning=Omitted,
    )
    outcome_relationships = computed_field(
        rows.shape.left.extract(lambda event: event.outcome_relationships),
        definition=FieldDefinition("The outcome relationship the event states."),
        meaning=Omitted,
    )
    exposure_outcome_notes = computed_field(
        rows.shape.left.extract(lambda event: event.exposure_outcome_notes),
        definition=FieldDefinition("The exposure-outcome notes the event states."),
        meaning=Omitted,
    )
    references = computed_field(
        rows.shape.left.extract(lambda event: event.references),
        definition=FieldDefinition("The reference the event cites."),
        meaning=Omitted,
    )
    associated_study_titles = computed_field(
        rows.shape.left.extract(lambda event: event.associated_study_titles),
        definition=FieldDefinition("The associated study titles the event states."),
        meaning=Omitted,
    )
    enrollment_start_years = computed_field(
        rows.shape.left.extract(lambda event: event.enrollment_start_years),
        definition=FieldDefinition("The enrollment start year the event states."),
        meaning=Omitted,
    )
    enrollment_end_years = computed_field(
        rows.shape.left.extract(lambda event: event.enrollment_end_years),
        definition=FieldDefinition("The enrollment end year the event states."),
        meaning=Omitted,
    )
    study_factors = computed_field(
        rows.shape.left.extract(lambda event: event.study_factors),
        definition=FieldDefinition("The study factors the event states."),
        meaning=Omitted,
    )

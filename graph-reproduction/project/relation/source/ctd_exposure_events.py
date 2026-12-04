"""The CTD exposure-event source relation."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.ctd import Ctd


class CtdExposureEvents(SourceRelation[Ctd]):
    options = SourceRelationOptions(
        name="ctd_exposure_events",
        contract=Contract(
            definition=Definition(
                grain="one row per exposure event",
                identity=("stressor_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the exposure events the exposure connections read, "
                    "through the stressor, marker and outcome each event states.",
                    limitations=(
                        Limitation(
                            "Rows whose linking fields are blank supply no "
                            "connection; a handful of rows carry unbalanced "
                            "quoting in free text and are skipped by the reader."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row pairs one stressor with one study outcome."),
                ),
            ),
        ),
    )

    stressor_id: Field[str] = field(
        definition=FieldDefinition("The MeSH stressor identifier."),
        meaning=Omitted,
    )
    stressor_name: Field[str] = field(
        definition=FieldDefinition("The stressor name."),
        meaning=Omitted,
    )
    disease_id: Field[str] = field(
        definition=FieldDefinition("The MeSH disease identifier, where stated."),
        meaning=Omitted,
    )
    disease_name: Field[str] = field(
        definition=FieldDefinition("The disease name, where stated."),
        meaning=Omitted,
    )
    phenotype_id: Field[str] = field(
        definition=FieldDefinition("The MeSH phenotype identifier, where stated."),
        meaning=Omitted,
    )
    phenotype_name: Field[str] = field(
        definition=FieldDefinition("The phenotype name, where stated."),
        meaning=Omitted,
    )
    anatomy: Field[str] = field(
        definition=FieldDefinition("The anatomy term the study states."),
        meaning=Omitted,
    )
    exposure_marker: Field[str] = field(
        definition=FieldDefinition(
            "The marker the study measures: a gene symbol where the marker is a "
            "gene, or the stressor name where the study measures the stressor."
        ),
        meaning=Omitted,
    )
    exposure_marker_id: Field[str] = field(
        definition=FieldDefinition(
            "The marker identifier the study states: an NCBI gene number, a MeSH "
            "identifier, or a stressor identifier."
        ),
        meaning=Omitted,
    )
    evidence_count: Field[str] = field(
        definition=FieldDefinition("The number of stressor samples the event states."),
        meaning=Omitted,
    )
    number_of_receptors: Field[str] = field(
        definition=FieldDefinition("The number of receptors the event states."),
        meaning=Omitted,
    )
    receptors: Field[str] = field(
        definition=FieldDefinition("The receptors the event names."),
        meaning=Omitted,
    )
    receptor_notes: Field[str] = field(
        definition=FieldDefinition("The receptor notes the event states."),
        meaning=Omitted,
    )
    smoking_statuses: Field[str] = field(
        definition=FieldDefinition("The smoking status the study states."),
        meaning=Omitted,
    )
    age: Field[str] = field(
        definition=FieldDefinition("The age value the study states."),
        meaning=Omitted,
    )
    age_units_of_measurement: Field[str] = field(
        definition=FieldDefinition("The time unit the study states for the age."),
        meaning=Omitted,
    )
    age_qualifier: Field[str] = field(
        definition=FieldDefinition("The age qualifier the study states."),
        meaning=Omitted,
    )
    sexes: Field[str] = field(
        definition=FieldDefinition("The sex the study states."),
        meaning=Omitted,
    )
    races: Field[str] = field(
        definition=FieldDefinition("The race the study states."),
        meaning=Omitted,
    )
    methods: Field[str] = field(
        definition=FieldDefinition("The methods the study states."),
        meaning=Omitted,
    )
    detection_limit: Field[str] = field(
        definition=FieldDefinition("The detection limit the study states."),
        meaning=Omitted,
    )
    detection_limit_uom: Field[str] = field(
        definition=FieldDefinition("The detection-limit unit the study states."),
        meaning=Omitted,
    )
    detection_frequency: Field[str] = field(
        definition=FieldDefinition("The detection frequency the study states."),
        meaning=Omitted,
    )
    mediums: Field[str] = field(
        definition=FieldDefinition("The medium the study states."),
        meaning=Omitted,
    )
    assay_notes: Field[str] = field(
        definition=FieldDefinition("The assay notes the study states."),
        meaning=Omitted,
    )
    study_countries: Field[str] = field(
        definition=FieldDefinition("The study countries the event states."),
        meaning=Omitted,
    )
    states_or_provinces: Field[str] = field(
        definition=FieldDefinition("The state or province the event states."),
        meaning=Omitted,
    )
    city_town_region_areas: Field[str] = field(
        definition=FieldDefinition("The city, town or region the event states."),
        meaning=Omitted,
    )
    exposure_event_notes: Field[str] = field(
        definition=FieldDefinition("The exposure-event notes the event states."),
        meaning=Omitted,
    )
    outcome_relationships: Field[str] = field(
        definition=FieldDefinition("The outcome relationship the event states."),
        meaning=Omitted,
    )
    exposure_outcome_notes: Field[str] = field(
        definition=FieldDefinition("The exposure-outcome notes the event states."),
        meaning=Omitted,
    )
    references: Field[str] = field(
        definition=FieldDefinition("The reference the event cites."),
        meaning=Omitted,
    )
    associated_study_titles: Field[str] = field(
        definition=FieldDefinition("The associated study titles the event states."),
        meaning=Omitted,
    )
    enrollment_start_years: Field[str] = field(
        definition=FieldDefinition("The enrollment start year the event states."),
        meaning=Omitted,
    )
    enrollment_end_years: Field[str] = field(
        definition=FieldDefinition("The enrollment end year the event states."),
        meaning=Omitted,
    )
    study_factors: Field[str] = field(
        definition=FieldDefinition("The study factors the event states."),
        meaning=Omitted,
    )
    source_categories: Field[str] = field(
        definition=FieldDefinition("The stressor source category the event states."),
        meaning=Omitted,
    )
    source_details: Field[str] = field(
        definition=FieldDefinition("The stressor source details the event states."),
        meaning=Omitted,
    )


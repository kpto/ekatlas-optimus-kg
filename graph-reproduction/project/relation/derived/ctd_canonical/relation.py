"""Each CTD exposure event with its disease in the canonical identity space."""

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

from project.relation.derived.disease_mesh_identity.relation import (
    DiseaseMeshIdentity,
)
from project.relation.source.ctd_exposure_events import CtdExposureEvents

events = CtdExposureEvents.row_source()
mesh = DiseaseMeshIdentity.row_source()

rows = events.join(
    mesh,
    on=lambda e, m: (e.disease_id, m.mesh_id),
    how="inner",
)


class CtdCanonical(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ctd_canonical",
        contract=Contract(
            definition=Definition(
                grain="one row per exposure event and resolved disease",
                identity=("stressor_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each exposure event whose disease the MeSH crosswalk "
                    "resolves with that disease expressed in the graph's canonical "
                    "identity space, so it meets an Open Targets or DisGeNET disease "
                    "edge on the same node.",
                    limitations=(
                        Limitation(
                            "An event whose disease the MeSH crosswalk does not "
                            "cover keeps no canonical node and supplies no edge here; "
                            "its MeSH identifier is not published as if it were "
                            "canonical."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one exposure event whose disease the crosswalk "
                        "places in the canonical identity space."
                    ),
                ),
            ),
        ),
    )

    stressor_id = computed_field(
        rows.shape.left.extract(lambda e: e.stressor_id),
        definition=FieldDefinition("The MeSH stressor identifier."),
        meaning=Omitted,
    )
    stressor_name = computed_field(
        rows.shape.left.extract(lambda e: e.stressor_name),
        definition=FieldDefinition("The stressor name."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.right.extract(lambda m: m.disease_id),
        definition=FieldDefinition("The canonical disease identifier."),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.left.extract(lambda e: e.disease_name),
        definition=FieldDefinition("The disease name CTD states."),
        meaning=Omitted,
    )
    phenotype_id = computed_field(
        rows.shape.left.extract(lambda e: e.phenotype_id),
        definition=FieldDefinition("The phenotype identifier CTD states."),
        meaning=Omitted,
    )
    phenotype_name = computed_field(
        rows.shape.left.extract(lambda e: e.phenotype_name),
        definition=FieldDefinition("The phenotype name CTD states."),
        meaning=Omitted,
    )
    anatomy = computed_field(
        rows.shape.left.extract(lambda e: e.anatomy),
        definition=FieldDefinition("The anatomy term the study states."),
        meaning=Omitted,
    )
    evidence_count = computed_field(
        rows.shape.left.extract(lambda e: e.evidence_count),
        definition=FieldDefinition("The number of stressor samples the event states."),
        meaning=Omitted,
    )
    number_of_receptors = computed_field(
        rows.shape.left.extract(lambda e: e.number_of_receptors),
        definition=FieldDefinition("The number of receptors the event states."),
        meaning=Omitted,
    )
    receptors = computed_field(
        rows.shape.left.extract(lambda e: e.receptors),
        definition=FieldDefinition("The receptors the event names."),
        meaning=Omitted,
    )
    receptor_notes = computed_field(
        rows.shape.left.extract(lambda e: e.receptor_notes),
        definition=FieldDefinition("The receptor notes the event states."),
        meaning=Omitted,
    )
    smoking_statuses = computed_field(
        rows.shape.left.extract(lambda e: e.smoking_statuses),
        definition=FieldDefinition("The smoking status the study states."),
        meaning=Omitted,
    )
    age = computed_field(
        rows.shape.left.extract(lambda e: e.age),
        definition=FieldDefinition("The age value the study states."),
        meaning=Omitted,
    )
    age_units_of_measurement = computed_field(
        rows.shape.left.extract(lambda e: e.age_units_of_measurement),
        definition=FieldDefinition("The time unit the study states for the age."),
        meaning=Omitted,
    )
    age_qualifier = computed_field(
        rows.shape.left.extract(lambda e: e.age_qualifier),
        definition=FieldDefinition("The age qualifier the study states."),
        meaning=Omitted,
    )
    sexes = computed_field(
        rows.shape.left.extract(lambda e: e.sexes),
        definition=FieldDefinition("The sex the study states."),
        meaning=Omitted,
    )
    races = computed_field(
        rows.shape.left.extract(lambda e: e.races),
        definition=FieldDefinition("The race the study states."),
        meaning=Omitted,
    )
    methods = computed_field(
        rows.shape.left.extract(lambda e: e.methods),
        definition=FieldDefinition("The methods the study states."),
        meaning=Omitted,
    )
    detection_limit = computed_field(
        rows.shape.left.extract(lambda e: e.detection_limit),
        definition=FieldDefinition("The detection limit the study states."),
        meaning=Omitted,
    )
    detection_limit_uom = computed_field(
        rows.shape.left.extract(lambda e: e.detection_limit_uom),
        definition=FieldDefinition("The detection-limit unit the study states."),
        meaning=Omitted,
    )
    detection_frequency = computed_field(
        rows.shape.left.extract(lambda e: e.detection_frequency),
        definition=FieldDefinition("The detection frequency the study states."),
        meaning=Omitted,
    )
    mediums = computed_field(
        rows.shape.left.extract(lambda e: e.mediums),
        definition=FieldDefinition("The medium the study states."),
        meaning=Omitted,
    )
    assay_notes = computed_field(
        rows.shape.left.extract(lambda e: e.assay_notes),
        definition=FieldDefinition("The assay notes the study states."),
        meaning=Omitted,
    )
    study_countries = computed_field(
        rows.shape.left.extract(lambda e: e.study_countries),
        definition=FieldDefinition("The study countries the event states."),
        meaning=Omitted,
    )
    states_or_provinces = computed_field(
        rows.shape.left.extract(lambda e: e.states_or_provinces),
        definition=FieldDefinition("The state or province the event states."),
        meaning=Omitted,
    )
    city_town_region_areas = computed_field(
        rows.shape.left.extract(lambda e: e.city_town_region_areas),
        definition=FieldDefinition("The city, town or region the event states."),
        meaning=Omitted,
    )
    exposure_event_notes = computed_field(
        rows.shape.left.extract(lambda e: e.exposure_event_notes),
        definition=FieldDefinition("The exposure-event notes the event states."),
        meaning=Omitted,
    )
    outcome_relationships = computed_field(
        rows.shape.left.extract(lambda e: e.outcome_relationships),
        definition=FieldDefinition("The outcome relationship the event states."),
        meaning=Omitted,
    )
    exposure_outcome_notes = computed_field(
        rows.shape.left.extract(lambda e: e.exposure_outcome_notes),
        definition=FieldDefinition("The exposure-outcome notes the event states."),
        meaning=Omitted,
    )
    references = computed_field(
        rows.shape.left.extract(lambda e: e.references),
        definition=FieldDefinition("The reference the event cites."),
        meaning=Omitted,
    )
    associated_study_titles = computed_field(
        rows.shape.left.extract(lambda e: e.associated_study_titles),
        definition=FieldDefinition("The associated study titles the event states."),
        meaning=Omitted,
    )
    enrollment_start_years = computed_field(
        rows.shape.left.extract(lambda e: e.enrollment_start_years),
        definition=FieldDefinition("The enrollment start year the event states."),
        meaning=Omitted,
    )
    enrollment_end_years = computed_field(
        rows.shape.left.extract(lambda e: e.enrollment_end_years),
        definition=FieldDefinition("The enrollment end year the event states."),
        meaning=Omitted,
    )
    study_factors = computed_field(
        rows.shape.left.extract(lambda e: e.study_factors),
        definition=FieldDefinition("The study factors the event states."),
        meaning=Omitted,
    )

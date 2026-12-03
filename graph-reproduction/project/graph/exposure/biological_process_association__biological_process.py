"""EXP-BPO edge."""

from ekatlas import (
    Array,
    Claim,
    Edge,
    EdgeLabel,
    EdgeOptions,
    Limitation,
    Meaning,
    PropertySlot,
    Purpose,
    property,
)

from project.graph.exposure.node import ExposureNode
from project.graph.biological_process.node import BiologicalProcessNode


class ExposureBiologicalProcessEdge(Edge[ExposureNode, BiologicalProcessNode]):

    options = EdgeOptions(
        name="exposure_biological_process",
        annotations=(EdgeLabel("EXP-BPO"),),
        meaning=Meaning(
            purpose=Purpose(
                "Use a EXP-BPO edge as the graph's assertion that an exposure is associated with a biological process, for a consumer assembling a cross-domain connection through exposure and biological_process.",
                limitations=(
                    Limitation("One edge exists per ordered endpoint pair and label; the source assertions it was collapsed from are retained as evidence, not published as parallel edges."),
                    Limitation("An association is not a mechanism and not a cause."),

                ),
            ),
            claims=(
                Claim("The edge runs from exposure to biological_process."),
                Claim("Its relation is one of: INTERACTS_WITH."),
                Claim("The assertion is symmetric between the two endpoints."),

            ),
        ),
    )

    relation: PropertySlot[str] = property(
        meaning=Meaning(
            claims=(Claim("The published relation, chosen from the source assertions."),),
        ),
    )
    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that directly or indirectly asserted the edge."),),
        ),
    )

    relation_assertions: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("Every source-relation assertion the collapse kept, as 'source|relation'."),),
        ),
    )
    relation_conflict: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(Claim("True when the asserted relations include two members of one mutually-exclusive group."),),
        ),
    )

    undirected: PropertySlot[bool] = property(
        meaning=Meaning(
            claims=(Claim("Whether the recovered direction treats the connection as symmetric."),),
        ),
    )

    evidence_count: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The number of stressor samples the event states."),)),
    )
    number_of_receptors: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The number of receptors the event states."),)),
    )
    receptors: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The receptors the event names."),)),
    )
    receptor_notes: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The receptor notes the event states."),)),
    )
    smoking_statuses: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The smoking status the study states."),)),
    )
    age_entries: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The age value the study states."),)),
    )
    age_range_values: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The age value the study states, when it is a bounded range."),),
        ),
    )
    age_mean_values: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The age value the study states, when its qualifier is a mean."),),
        ),
    )
    age_median_values: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The age value the study states, when its qualifier is a median."),),
        ),
    )
    age_point_values: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The age value the study states, when it is a bare point estimate."),),
        ),
    )
    age_open_range_values: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The age value the study states, when it is an open-ended comparison bound."),),
        ),
    )
    sexes: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The sex the study states."),)),
    )
    races: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The race the study states."),)),
    )
    methods: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The methods the study states."),)),
    )
    detection_limit: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The detection limit the study states."),)),
    )
    detection_limit_uom: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The detection-limit unit the study states."),)),
    )
    detection_frequency: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The detection frequency the study states."),)),
    )
    mediums: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The medium the study states."),)),
    )
    assay_notes: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The assay notes the study states."),)),
    )
    study_countries: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The study countries the event states."),)),
    )
    states_or_provinces: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The state or province the event states."),)),
    )
    city_town_region_areas: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The city, town or region the event states."),)),
    )
    exposure_event_notes: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The exposure-event notes the event states."),)),
    )
    outcome_relationships: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The outcome relationship the event states."),)),
    )
    exposure_outcome_notes: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The exposure-outcome notes the event states."),)),
    )
    references: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The reference the event cites."),)),
    )
    associated_study_titles: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The associated study titles the event states."),)),
    )
    enrollment_start_years: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The enrollment start year the event states."),)),
    )
    enrollment_end_years: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The enrollment end year the event states."),)),
    )
    study_factors: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The study factors the event states."),)),
    )

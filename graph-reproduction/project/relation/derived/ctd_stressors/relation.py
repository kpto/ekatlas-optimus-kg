"""One row per stressor the exposure events name."""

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
    Selection,
    Shape,
    computed_field,
)

from project.relation.source.ctd_exposure_events import CtdExposureEvents


class StressorKey(Shape):
    stressor_id: Selection[str]


events = CtdExposureEvents.row_source()

grouped = events.group_by(
    keys=StressorKey,
    by=lambda event: {"stressor_id": event.stressor_id.alter_rows().drop_null()},
)


class CtdStressors(DerivedRelation(grouped)):
    options = DerivedRelationOptions(
        name="ctd_stressors",
        contract=Contract(
            definition=Definition(
                grain="one row per stressor",
                identity=("stressor_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the set of stressors the exposure events name, so a "
                    "marker can be tested against it without repeating the event "
                    "rows.",
                    limitations=(
                        Limitation(
                            "A stressor is present only because some event names "
                            "it; the set carries no stressor the file omits."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one distinct stressor identifier."),
                ),
            ),
        ),
    )

    stressor_id = computed_field(
        grouped.shape.by.extract(lambda key: key.stressor_id),
        definition=FieldDefinition("The MeSH stressor identifier."),
        meaning=Omitted,
    )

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
                    "Supply the exposure events the exposure-disease connection "
                    "reads.",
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

"""The Open Targets drug-indication source relation."""

from ekatlas import (
    Array,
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
    Struct,
    field,
)

from project.asset.open_targets import OpenTargets


class Indication(Struct):
    disease: Field[str] = field(
        definition=FieldDefinition(
            "The disease identifier Open Targets states for the indication."
        ),
        meaning=Omitted,
    )
    efo_name: Field[str] = field(
        name="efoName",
        definition=FieldDefinition("The disease label Open Targets states."),
        meaning=Omitted,
    )
    max_phase: Field[float] = field(
        name="maxPhaseForIndication",
        definition=FieldDefinition(
            "The highest clinical-trial phase Open Targets records for the "
            "indication.",
        ),
        meaning=Omitted,
    )


class OpenTargetsIndications(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="open_targets_indications",
        contract=Contract(
            definition=Definition(
                grain="one row per drug molecule, with its indications nested",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the drug-disease indications Open Targets asserts.",
                    limitations=(
                        Limitation(
                            "A nested indication is one drug-disease pair; the row "
                            "keeps every pair the molecule states."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one drug molecule and its indication list."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        name="id",
        definition=FieldDefinition("The ChEMBL identifier Open Targets states."),
        meaning=Omitted,
    )
    indications: Field[Array[Indication]] = field(
        name="indications",
        definition=FieldDefinition(
            "The indications asserted for the molecule, each one drug and one "
            "disease."
        ),
        meaning=Omitted,
    )

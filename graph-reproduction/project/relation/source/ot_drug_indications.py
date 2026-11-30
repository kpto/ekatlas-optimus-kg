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

from project.asset.opentargets import OpenTargets


class IndicationReference(Struct):
    source: Field[str] = field(
        definition=FieldDefinition("The evidence source the reference names."),
        meaning=Omitted,
    )
    ids: Field[Array[str]] = field(
        definition=FieldDefinition("The identifiers the reference states."),
        meaning=Omitted,
    )


class Indication(Struct):
    disease: Field[str] = field(
        definition=FieldDefinition("The disease or pathway identifier indicated."),
        meaning=Omitted,
    )
    efo_name: Field[str] = field(
        name="efoName",
        definition=FieldDefinition("The indication name stated."),
        meaning=Omitted,
    )
    max_phase: Field[float] = field(
        name="maxPhaseForIndication",
        definition=FieldDefinition(
            "The highest clinical trial phase reached for the indication."
        ),
        meaning=Omitted,
    )
    references: Field[Array[IndicationReference]] = field(
        definition=FieldDefinition(
            "The evidence references the indication states."
        ),
        meaning=Omitted,
    )


class OpenTargetsIndications(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_drug_indications",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets molecule",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the indications each molecule asserts, for the "
                    "drug-disease and drug-process connections.",
                    limitations=(
                        Limitation(
                            "An indication is a source assertion about a use, not "
                            "an approved label."
                        ),
                    ),
                ),
                claims=(
                    Claim("Each nested indication states one disease and its phase."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    indications: Field[Array[Indication]] = field(
        definition=FieldDefinition("The indications the molecule states."),
        meaning=Omitted,
    )

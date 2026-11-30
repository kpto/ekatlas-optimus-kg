"""Open Targets diseases: the disease register."""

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
    field,
)

from project.asset.opentargets import OpenTargets


class OpenTargetsDiseases(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_diseases",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets disease",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the disease register the disease-gene connection reads.",
                    limitations=(
                        Limitation(
                            "The identifier is the Open Targets disease id (an "
                            "ontology CURIE), not a resolved MONDO id."
                        ),
                    ),
                ),
                claims=(
                    Claim("Each row is one disease concept."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The Open Targets disease identifier."),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=FieldDefinition("The disease display name."),
        meaning=Omitted,
    )
    parents: Field[Array[str]] = field(
        definition=FieldDefinition(
            "The immediate parent disease identifiers the platform states."
        ),
        meaning=Omitted,
    )

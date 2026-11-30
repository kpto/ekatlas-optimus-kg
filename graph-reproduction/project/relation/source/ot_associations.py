"""Open Targets aggregate target-disease associations."""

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

from project.asset.opentargets import OpenTargets


class OpenTargetsAssociations(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_associations",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets disease-target association",
                identity=("diseaseId", "targetId"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the aggregate disease-gene associations the connection "
                    "reads.",
                    limitations=(
                        Limitation(
                            "The score is Open Targets' aggregate; it is not "
                            "comparable with another source's score."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row asserts one disease-target association."),
                ),
            ),
        ),
    )

    disease_id: Field[str] = field(
        name="diseaseId",
        definition=FieldDefinition("The Open Targets disease identifier."),
        meaning=Omitted,
    )
    target_id: Field[str] = field(
        name="targetId",
        definition=FieldDefinition("The Ensembl gene identifier."),
        meaning=Omitted,
    )
    score: Field[float] = field(
        definition=FieldDefinition("The aggregate association score."),
        meaning=Omitted,
    )
    evidence_count: Field[int] = field(
        name="evidenceCount",
        definition=FieldDefinition("The number of evidence strings the platform states."),
        meaning=Omitted,
    )

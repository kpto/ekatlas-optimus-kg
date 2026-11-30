"""The Open Targets drug-molecule source relation."""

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

from project.asset.open_targets import OpenTargets


class OpenTargetsDrugs(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="open_targets_drugs",
        contract=Contract(
            definition=Definition(
                grain="one row per drug molecule",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the drug molecules the triage names and traverses to.",
                    limitations=(
                        Limitation(
                            "A molecule states its ChEMBL identifier, not a "
                            "crosswalked DrugBank or RxNorm identifier."
                        ),
                    ),
                ),
                claims=(Claim("One row is one drug molecule."),),
            ),
        ),
    )

    id: Field[str] = field(
        name="id",
        definition=FieldDefinition("The ChEMBL identifier Open Targets states."),
        meaning=Omitted,
    )
    name: Field[str] = field(
        name="name",
        definition=FieldDefinition("The drug name Open Targets states."),
        meaning=Omitted,
    )

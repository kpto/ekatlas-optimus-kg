"""The Open Targets drug-mechanism source relation."""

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

from project.asset.open_targets import OpenTargets


class OpenTargetsMechanisms(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="open_targets_mechanisms",
        contract=Contract(
            definition=Definition(
                grain="one row per stated mechanism of action, with its drug and "
                "target lists nested",
                identity=("actionType", "mechanismOfAction"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the mechanisms of action Open Targets asserts between a "
                    "drug and its targets.",
                    limitations=(
                        Limitation(
                            "One row states many drugs and many targets; the pairs "
                            "are the assertion, not the row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one action type applied to a set of drugs and a "
                        "set of gene targets."
                    ),
                ),
            ),
        ),
    )

    action_type: Field[str] = field(
        name="actionType",
        definition=FieldDefinition(
            "The action type Open Targets states, such as INHIBITOR."
        ),
        meaning=Omitted,
    )
    mechanism_of_action: Field[str] = field(
        name="mechanismOfAction",
        definition=FieldDefinition(
            "The mechanism label Open Targets states for the action."
        ),
        meaning=Omitted,
    )
    chembl_ids: Field[Array[str]] = field(
        name="chemblIds",
        definition=FieldDefinition("The ChEMBL identifiers of the acting drugs."),
        meaning=Omitted,
    )
    targets: Field[Array[str]] = field(
        name="targets",
        definition=FieldDefinition("The Ensembl identifiers of the acted-on genes."),
        meaning=Omitted,
    )
    target_name: Field[str] = field(
        name="targetName",
        definition=FieldDefinition("The target label Open Targets states."),
        meaning=Omitted,
    )

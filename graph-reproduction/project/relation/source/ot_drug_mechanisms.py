"""The Open Targets drug-mechanism-of-action source relation."""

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


class MechanismReference(Struct):
    source: Field[str] = field(
        definition=FieldDefinition("The evidence source the reference names."),
        meaning=Omitted,
    )
    ids: Field[Array[str]] = field(
        definition=FieldDefinition("The identifiers the reference states."),
        meaning=Omitted,
    )
    urls: Field[Array[str]] = field(
        definition=FieldDefinition("The URLs the reference states."),
        meaning=Omitted,
    )


class OpenTargetsMechanisms(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_drug_mechanisms",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets mechanism of action",
                identity=("actionType", "mechanismOfAction", "targetName"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the mechanism-of-action rows the drug-gene connection "
                    "reads.",
                    limitations=(
                        Limitation(
                            "A mechanism row names the drugs and targets a source "
                            "asserts; it is not a measured potency."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row states an action type for a set of drugs on a "
                          "set of targets."),
                ),
            ),
        ),
    )

    action_type: Field[str] = field(
        name="actionType",
        definition=FieldDefinition("The action type the source states."),
        meaning=Omitted,
    )
    mechanism_of_action: Field[str] = field(
        name="mechanismOfAction",
        definition=FieldDefinition("The mechanism description stated."),
        meaning=Omitted,
    )
    chembl_ids: Field[Array[str]] = field(
        name="chemblIds",
        definition=FieldDefinition("The ChEMBL molecule ids the row names."),
        meaning=Omitted,
    )
    target_name: Field[str] = field(
        name="targetName",
        definition=FieldDefinition("The target name stated."),
        meaning=Omitted,
    )
    targets: Field[Array[str]] = field(
        definition=FieldDefinition("The Ensembl target ids the row names."),
        meaning=Omitted,
    )
    references: Field[Array[MechanismReference]] = field(
        definition=FieldDefinition(
            "The evidence references the mechanism row states."
        ),
        meaning=Omitted,
    )

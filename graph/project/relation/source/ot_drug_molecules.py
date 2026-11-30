"""The Open Targets molecule source relation."""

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


class OpenTargetsMolecules(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_drug_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets molecule",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the molecule register and its parent-child structure "
                    "the drug and drug-drug connections read.",
                    limitations=(
                        Limitation(
                            "The identifier is a ChEMBL id; a DrugBank or RxNorm "
                            "key is a different record."
                        ),
                    ),
                ),
                claims=(
                    Claim("A molecule states one ChEMBL id and its name."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=FieldDefinition("The molecule display name."),
        meaning=Omitted,
    )
    parent_id: Field[str] = field(
        name="parentId",
        definition=FieldDefinition("The parent molecule id, where stated."),
        meaning=Omitted,
    )
    child_chembl_ids: Field[Array[str]] = field(
        name="childChemblIds",
        definition=FieldDefinition("The child molecule ids the parent states."),
        meaning=Omitted,
    )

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
    canonical_smiles: Field[str] = field(
        name="canonicalSmiles",
        definition=FieldDefinition("The canonical SMILES the platform states."),
        meaning=Omitted,
    )
    inchi_key: Field[str] = field(
        name="inchiKey",
        definition=FieldDefinition("The InChI key the platform states."),
        meaning=Omitted,
    )
    drug_type: Field[str] = field(
        name="drugType",
        definition=FieldDefinition("The molecule type the platform states."),
        meaning=Omitted,
    )
    is_approved: Field[bool] = field(
        name="isApproved",
        definition=FieldDefinition("Whether the platform marks the molecule approved."),
        meaning=Omitted,
    )
    year_of_first_approval: Field[int] = field(
        name="yearOfFirstApproval",
        definition=FieldDefinition("The first approval year the platform states."),
        meaning=Omitted,
    )
    maximum_clinical_trial_phase: Field[float] = field(
        name="maximumClinicalTrialPhase",
        definition=FieldDefinition("The maximum clinical trial phase stated."),
        meaning=Omitted,
    )
    has_been_withdrawn: Field[bool] = field(
        name="hasBeenWithdrawn",
        definition=FieldDefinition("Whether the platform marks the molecule withdrawn."),
        meaning=Omitted,
    )
    black_box_warning: Field[bool] = field(
        name="blackBoxWarning",
        definition=FieldDefinition("Whether the platform states a black-box warning."),
        meaning=Omitted,
    )
    trade_names: Field[Array[str]] = field(
        name="tradeNames",
        definition=FieldDefinition("The trade names the platform states."),
        meaning=Omitted,
    )
    synonyms: Field[Array[str]] = field(
        definition=FieldDefinition("The synonyms the platform states."),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=FieldDefinition("The molecule description the platform states."),
        meaning=Omitted,
    )

"""The DrugCentral structure source relation: one row per structure."""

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

from project.asset.drugcentral import Drugcentral


class DrugcentralStructures(SourceRelation[Drugcentral]):
    options = SourceRelationOptions(
        name="drugcentral_structures",
        contract=Contract(
            definition=Definition(
                grain="one row per DrugCentral structure",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the structural descriptors the drug record is enriched "
                    "with.",
                    limitations=(
                        Limitation(
                            "A field the archive marks absent is absent, not zero."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row states one structure's computed descriptors."),
                ),
            ),
        ),
    )

    struct_id: Field[str] = field(
        name="id",
        definition=FieldDefinition("The DrugCentral structure identifier."),
        meaning=Omitted,
    )
    cd_id: Field[str] = field(
        definition=FieldDefinition("The Chemical Development identifier."),
        meaning=Omitted,
    )
    cd_formula: Field[str] = field(
        definition=FieldDefinition("The molecular formula stated."),
        meaning=Omitted,
    )
    cd_molweight: Field[str] = field(
        definition=FieldDefinition("The molecular weight stated."),
        meaning=Omitted,
    )
    clogp: Field[str] = field(
        definition=FieldDefinition("The calculated log P stated."),
        meaning=Omitted,
    )
    alogs: Field[str] = field(
        definition=FieldDefinition("The ALOGPS value stated."),
        meaning=Omitted,
    )
    cas_reg_no: Field[str] = field(
        definition=FieldDefinition("The CAS registry number stated."),
        meaning=Omitted,
    )
    tpsa: Field[str] = field(
        definition=FieldDefinition("The topological polar surface area stated."),
        meaning=Omitted,
    )
    lipinski: Field[str] = field(
        definition=FieldDefinition("The Lipinski rule-of-five result stated."),
        meaning=Omitted,
    )
    no_formulations: Field[str] = field(
        definition=FieldDefinition("The number of formulations stated."),
        meaning=Omitted,
    )
    mrdef: Field[str] = field(
        definition=FieldDefinition("The Medical Subject Headings definition stated."),
        meaning=Omitted,
    )
    enhanced_stereo: Field[str] = field(
        definition=FieldDefinition("The enhanced stereochemistry stated."),
        meaning=Omitted,
    )
    arom_c: Field[str] = field(
        definition=FieldDefinition("The aromatic carbon count stated."),
        meaning=Omitted,
    )
    sp_c: Field[str] = field(
        definition=FieldDefinition("The sp carbon count stated."),
        meaning=Omitted,
    )
    halogen: Field[str] = field(
        definition=FieldDefinition("The halogen count stated."),
        meaning=Omitted,
    )
    rotb: Field[str] = field(
        definition=FieldDefinition("The rotatable-bond count stated."),
        meaning=Omitted,
    )
    o_n: Field[str] = field(
        definition=FieldDefinition("The oxygen-nitrogen count stated."),
        meaning=Omitted,
    )
    oh_nh: Field[str] = field(
        definition=FieldDefinition("The OH-NH count stated."),
        meaning=Omitted,
    )
    inchi: Field[str] = field(
        definition=FieldDefinition("The InChI string stated."),
        meaning=Omitted,
    )
    smiles: Field[str] = field(
        definition=FieldDefinition("The SMILES string stated."),
        meaning=Omitted,
    )
    rgb: Field[str] = field(
        definition=FieldDefinition("The render colour stated."),
        meaning=Omitted,
    )
    fda_labels: Field[str] = field(
        definition=FieldDefinition("The FDA label flag stated."),
        meaning=Omitted,
    )
    status: Field[str] = field(
        definition=FieldDefinition("The structure status stated."),
        meaning=Omitted,
    )

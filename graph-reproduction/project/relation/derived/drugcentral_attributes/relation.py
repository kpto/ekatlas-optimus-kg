"""Publish the DrugCentral descriptors of each ChEMBL-keyed drug."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.source.drugcentral_identifiers import DrugcentralIdentifiers
from project.relation.source.drugcentral_structures import DrugcentralStructures

structures = DrugcentralStructures.row_source()
identifiers = DrugcentralIdentifiers.row_source().where(
    lambda row: row.id_type.alter_rows().drop_null().equals("ChEMBL_ID")
)

rows = structures.join(
    identifiers,
    on=lambda s, i: (s.struct_id, i.struct_id),
    how="inner",
)


class DrugcentralAttributes(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="drugcentral_attributes",
        contract=Contract(
            definition=Definition(
                grain="one row per structure and ChEMBL identifier",
                identity=("drug_id", "struct_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each structure's computed descriptors under the ChEMBL "
                    "identifier the drug record is keyed by, so the descriptors "
                    "meet the Open Targets molecule they describe.",
                    limitations=(
                        Limitation(
                            "Only structures that state a ChEMBL identifier are "
                            "published; a structure without one keeps no drug "
                            "descriptor here."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row states one structure's descriptors keyed by its "
                          "ChEMBL identifier."),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.right.extract(lambda i: i.identifier),
        definition=FieldDefinition("The ChEMBL identifier."),
        meaning=Omitted,
    )
    struct_id = computed_field(
        rows.shape.left.extract(lambda s: s.struct_id),
        definition=FieldDefinition("The DrugCentral structure identifier."),
        meaning=Omitted,
    )
    cd_id = computed_field(
        rows.shape.left.extract(lambda s: s.cd_id),
        definition=FieldDefinition("The Chemical Development identifier."),
        meaning=Omitted,
    )
    cd_formula = computed_field(
        rows.shape.left.extract(lambda s: s.cd_formula),
        definition=FieldDefinition("The molecular formula stated."),
        meaning=Omitted,
    )
    cd_mol_weight = computed_field(
        rows.shape.left.extract(lambda s: s.cd_molweight),
        definition=FieldDefinition("The molecular weight stated."),
        meaning=Omitted,
    )
    calculated_log_p = computed_field(
        rows.shape.left.extract(lambda s: s.clogp),
        definition=FieldDefinition("The calculated log P stated."),
        meaning=Omitted,
    )
    alogs = computed_field(
        rows.shape.left.extract(lambda s: s.alogs),
        definition=FieldDefinition("The ALOGPS value stated."),
        meaning=Omitted,
    )
    chemical_abstracts_service_number = computed_field(
        rows.shape.left.extract(lambda s: s.cas_reg_no),
        definition=FieldDefinition("The CAS registry number stated."),
        meaning=Omitted,
    )
    tpsa = computed_field(
        rows.shape.left.extract(lambda s: s.tpsa),
        definition=FieldDefinition("The topological polar surface area stated."),
        meaning=Omitted,
    )
    lipinski = computed_field(
        rows.shape.left.extract(lambda s: s.lipinski),
        definition=FieldDefinition("The Lipinski rule-of-five result stated."),
        meaning=Omitted,
    )
    number_of_formulations = computed_field(
        rows.shape.left.extract(lambda s: s.no_formulations),
        definition=FieldDefinition("The number of formulations stated."),
        meaning=Omitted,
    )
    mrdef = computed_field(
        rows.shape.left.extract(lambda s: s.mrdef),
        definition=FieldDefinition("The Medical Subject Headings definition stated."),
        meaning=Omitted,
    )
    enhanced_stereo = computed_field(
        rows.shape.left.extract(lambda s: s.enhanced_stereo),
        definition=FieldDefinition("The enhanced stereochemistry stated."),
        meaning=Omitted,
    )
    aromatic_carbons = computed_field(
        rows.shape.left.extract(lambda s: s.arom_c),
        definition=FieldDefinition("The aromatic carbon count stated."),
        meaning=Omitted,
    )
    sp_count = computed_field(
        rows.shape.left.extract(lambda s: s.sp_c),
        definition=FieldDefinition("The sp carbon count stated."),
        meaning=Omitted,
    )
    halogen_count = computed_field(
        rows.shape.left.extract(lambda s: s.halogen),
        definition=FieldDefinition("The halogen count stated."),
        meaning=Omitted,
    )
    rotatable_bonds = computed_field(
        rows.shape.left.extract(lambda s: s.rotb),
        definition=FieldDefinition("The rotatable-bond count stated."),
        meaning=Omitted,
    )
    o_n = computed_field(
        rows.shape.left.extract(lambda s: s.o_n),
        definition=FieldDefinition("The oxygen-nitrogen count stated."),
        meaning=Omitted,
    )
    oh_nh = computed_field(
        rows.shape.left.extract(lambda s: s.oh_nh),
        definition=FieldDefinition("The OH-NH count stated."),
        meaning=Omitted,
    )
    inchi = computed_field(
        rows.shape.left.extract(lambda s: s.inchi),
        definition=FieldDefinition("The InChI string stated."),
        meaning=Omitted,
    )
    rgb = computed_field(
        rows.shape.left.extract(lambda s: s.rgb),
        definition=FieldDefinition("The render colour stated."),
        meaning=Omitted,
    )
    fda_labels = computed_field(
        rows.shape.left.extract(lambda s: s.fda_labels),
        definition=FieldDefinition("The FDA label flag stated."),
        meaning=Omitted,
    )
    status = computed_field(
        rows.shape.left.extract(lambda s: s.status),
        definition=FieldDefinition("The structure status stated."),
        meaning=Omitted,
    )

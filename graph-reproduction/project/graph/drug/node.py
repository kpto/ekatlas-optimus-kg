"""drug record."""

from ekatlas import (
    Array,
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class DrugNode(Node):

    options = NodeOptions(
        name="drug",
        meaning=Meaning(
            purpose=Purpose(
                "Use a drug record as the pharmacological entity a consumer traverses to when following disease, gene or phenotype connections.",
                limitations=(Limitation("The same molecule may appear under more than one identifier when its sources do not crosswalk."),),
            ),
            claims=(Claim("A drug record is identified by a ChEMBL, DrugBank or RxNorm ingredient identifier."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The drug name as the contributing source writes it."),)),
    )

    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that contributed the record."),),
        ),
    )
    inchi_key: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The InChI key the source states."),)),
    )
    type: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The molecule type the source states."),)),
    )
    synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The synonyms the source states."),)),
    )
    description: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The molecule description the source states."),)),
    )
    canonical_smiles: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The canonical SMILES the source states."),)),
    )
    black_box_warning: PropertySlot[bool | None] = property(
        meaning=Meaning(claims=(Claim("Whether the source states a black-box warning."),)),
    )
    year_of_first_approval: PropertySlot[int | None] = property(
        meaning=Meaning(claims=(Claim("The first approval year the source states."),)),
    )
    maximum_clinical_trial_phase: PropertySlot[float | None] = property(
        meaning=Meaning(claims=(Claim("The maximum clinical trial phase stated."),)),
    )
    has_been_withdrawn: PropertySlot[bool | None] = property(
        meaning=Meaning(claims=(Claim("Whether the source marks the molecule withdrawn."),)),
    )
    is_approved: PropertySlot[bool | None] = property(
        meaning=Meaning(claims=(Claim("Whether the source marks the molecule approved."),)),
    )
    trade_names: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The trade names the source states."),)),
    )
    unique_ingredient_identifier: PropertySlot[str | None] = property(
        meaning=Meaning(
            claims=(Claim("The FDA Unique Ingredient Identifier the source states."),),
        ),
    )
    struct_id: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The DrugCentral structure identifier the source states."),)),
    )
    cd_id: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The Chemical Development identifier the source states."),)),
    )
    cd_formula: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The molecular formula the source states."),)),
    )
    cd_mol_weight: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The molecular weight the source states."),)),
    )
    calculated_log_p: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The calculated log P the source states."),)),
    )
    alogs: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The ALOGPS value the source states."),)),
    )
    chemical_abstracts_service_number: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The CAS registry number the source states."),)),
    )
    tpsa: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The topological polar surface area the source states."),)),
    )
    lipinski: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The Lipinski rule-of-five result the source states."),)),
    )
    number_of_formulations: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The number of formulations the source states."),)),
    )
    mrdef: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The Medical Subject Headings definition the source states."),)),
    )
    enhanced_stereo: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The enhanced stereochemistry the source states."),)),
    )
    aromatic_carbons: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The aromatic carbon count the source states."),)),
    )
    sp_count: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The sp carbon count the source states."),)),
    )
    halogen_count: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The halogen count the source states."),)),
    )
    rotatable_bonds: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The rotatable-bond count the source states."),)),
    )
    o_n: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The oxygen-nitrogen count the source states."),)),
    )
    oh_nh: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The OH-NH count the source states."),)),
    )
    inchi: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The InChI string the source states."),)),
    )
    rgb: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The render colour the source states."),)),
    )
    fda_labels: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The FDA label flag the source states."),)),
    )
    status: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The structure status the source states."),)),
    )

    accession_numbers: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The external identifiers the source states."),)),
    )

    source_ids: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The identifiers' namespaces the source states."),)),
    )

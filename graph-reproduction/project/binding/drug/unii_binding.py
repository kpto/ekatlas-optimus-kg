"""Bind the DrugCentral UNII identifiers to the drug record."""

from ekatlas import (
    ArrayType,
    BindingOptions,
    BOOL,
    Claim,
    FLOAT,
    INT,
    Limitation,
    Meaning,
    NodeValues,
    NullableType,
    Purpose,
    STR,
    node_binding,
    value_expression,
)

from project.graph.drug.node import DrugNode
from project.relation.derived.drugcentral_unii_identifiers.relation import (
    DrugcentralUniiIdentifiers,
)


drugcentral_unii_binding = node_binding(
    target=DrugNode,
    rows=DrugcentralUniiIdentifiers.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.drug_id.alter_rows().drop_null(),
        properties=DrugNode(
            name=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["drugcentral"]),
            inchi_key=value_expression(None, logical_type=NullableType(STR)),
            type=value_expression(None, logical_type=NullableType(STR)),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            description=value_expression(None, logical_type=NullableType(STR)),
            canonical_smiles=value_expression(None, logical_type=NullableType(STR)),
            black_box_warning=value_expression(None, logical_type=NullableType(BOOL)),
            year_of_first_approval=value_expression(None, logical_type=NullableType(INT)),
            maximum_clinical_trial_phase=value_expression(None, logical_type=NullableType(FLOAT)),
            has_been_withdrawn=value_expression(None, logical_type=NullableType(BOOL)),
            is_approved=value_expression(None, logical_type=NullableType(BOOL)),
            trade_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            unique_ingredient_identifier=row.unique_ingredient_identifier,
            struct_id=value_expression(None, logical_type=NullableType(STR)),
            cd_id=value_expression(None, logical_type=NullableType(STR)),
            cd_formula=value_expression(None, logical_type=NullableType(STR)),
            cd_mol_weight=value_expression(None, logical_type=NullableType(STR)),
            calculated_log_p=value_expression(None, logical_type=NullableType(STR)),
            alogs=value_expression(None, logical_type=NullableType(STR)),
            chemical_abstracts_service_number=value_expression(None, logical_type=NullableType(STR)),
            tpsa=value_expression(None, logical_type=NullableType(STR)),
            lipinski=value_expression(None, logical_type=NullableType(STR)),
            number_of_formulations=value_expression(None, logical_type=NullableType(STR)),
            mrdef=value_expression(None, logical_type=NullableType(STR)),
            enhanced_stereo=value_expression(None, logical_type=NullableType(STR)),
            aromatic_carbons=value_expression(None, logical_type=NullableType(STR)),
            sp_count=value_expression(None, logical_type=NullableType(STR)),
            halogen_count=value_expression(None, logical_type=NullableType(STR)),
            rotatable_bonds=value_expression(None, logical_type=NullableType(STR)),
            o_n=value_expression(None, logical_type=NullableType(STR)),
            oh_nh=value_expression(None, logical_type=NullableType(STR)),
            inchi=value_expression(None, logical_type=NullableType(STR)),
            rgb=value_expression(None, logical_type=NullableType(STR)),
            fda_labels=value_expression(None, logical_type=NullableType(STR)),
            status=value_expression(None, logical_type=NullableType(STR)),
            accession_numbers=value_expression(None, logical_type=NullableType(STR)),
            source_ids=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="drugcentral_unii",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugcentral_unii_identifiers relation fulfils the drug record "
                "use as the chemical entity a consumer traverses to: each "
                "drugcentral_unii_identifiers row supplies one drug node keyed by "
                "its ChEMBL identifier and carrying the FDA Unique Ingredient "
                "Identifier the archive states for that structure.",
                limitations=(
                    Limitation(
                        "A structure without a stated UNII, or without a ChEMBL "
                        "identifier, supplies no value; the record's other "
                        "properties come from the other drug bindings."
                    ),
                ),
            ),
            claims=(
                Claim("One UNII row produces one drug node keyed by ChEMBL."),
            ),
        ),
    ),
)

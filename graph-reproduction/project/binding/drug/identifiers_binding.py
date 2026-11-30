"""Bind the DrugCentral external identifiers to the drug record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)
from ekatlas.kernel import ArrayType, BOOL, FLOAT, INT, NullableType, STR

from project.graph.drug.node import DrugNode
from project.relation.derived.drugcentral_joint_identifiers.relation import (
    DrugcentralJointIdentifiers,
)


drugcentral_identifiers_binding = node_binding(
    target=DrugNode,
    rows=DrugcentralJointIdentifiers.row_source(),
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
            accession_numbers=row.identifier,
            source_ids=row.id_type,
            unique_ingredient_identifier=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="drugcentral_identifiers",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugcentral_joint_identifiers relation fulfils the drug record "
                "use as the chemical entity a consumer traverses to: each row "
                "supplies one drug node keyed by its ChEMBL identifier, carrying an "
                "external accession and its namespace, covering every identifier the "
                "structure states.",
                limitations=(
                    Limitation(
                        "An identifier is one of several a structure states; the "
                        "record keeps the representative the merge selects."
                    ),
                ),
            ),
            claims=(Claim("One structure identifier produces one drug node."),),
        ),
    ),
)

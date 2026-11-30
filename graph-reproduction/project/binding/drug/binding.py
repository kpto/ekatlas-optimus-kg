"""Bind the Open Targets molecules to the drug record."""

from ekatlas import (
    value_expression,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from ekatlas.kernel import ArrayType, BOOL, FLOAT, INT, NullableType, STR

from project.graph.drug.node import DrugNode
from project.relation.source.ot_drug_molecules import OpenTargetsMolecules


drug_binding = node_binding(
    target=DrugNode,
    rows=OpenTargetsMolecules.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=DrugNode(
            accession_numbers=value_expression(None, logical_type=NullableType(STR)),
            source_ids=value_expression(None, logical_type=NullableType(STR)),
            unique_ingredient_identifier=value_expression(None, logical_type=NullableType(STR)),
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
            inchi_key=row.inchi_key,
            type=row.drug_type,
            synonyms=row.synonyms,
            description=row.description,
            canonical_smiles=row.canonical_smiles,
            black_box_warning=row.black_box_warning,
            year_of_first_approval=row.year_of_first_approval,
            maximum_clinical_trial_phase=row.maximum_clinical_trial_phase,
            has_been_withdrawn=row.has_been_withdrawn,
            is_approved=row.is_approved,
            trade_names=row.trade_names,
            sources=value_expression(["open_targets"]),
name=row.name),
    ),
    name="opentargets_drug",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_molecules relation fulfils the drug record use as the "
                "pharmacological entity a consumer traverses to: each "
                "ot_drug_molecules row supplies one drug node keyed by its ChEMBL "
                "identifier, covering every molecule the platform lists, and a row "
                "with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "Its key is a ChEMBL id; a DrugBank or RxNorm ingredient "
                        "the other drug connections name remains a separate record."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets molecule row produces one drug node."),),
        ),
    ),
)

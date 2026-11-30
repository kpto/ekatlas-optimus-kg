"""Bind the Open Targets molecule children to the drug record."""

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
from project.relation.derived.ot_drug_parent_edges.relation import (
    OpenTargetsDrugParentEdges,
)


opentargets_drug_child_binding = node_binding(
    target=DrugNode,
    rows=OpenTargetsDrugParentEdges.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.child_id,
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
            sources=value_expression(["open_targets"]),

            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="opentargets_drug_child",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_drug_parent_edges relation fulfils the drug record use as "
                "the child form a consumer traverses to: each ot_drug_parent_edges "
                "row supplies one drug node keyed by its child ChEMBL identifier, "
                "covering every child the parent states.",
                limitations=(
                    Limitation(
                        "A child identifier the molecule register omits has no "
                        "stated name, so the label is absent; this record exists so "
                        "a drug-drug edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One parent-child row produces one child drug node."),),
        ),
    ),
)

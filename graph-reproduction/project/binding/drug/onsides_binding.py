"""Bind the OnSIDES RxNorm ingredients to the drug record."""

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
from project.relation.source.onsides_high_confidence import OnsidesHighConfidence


onsides_drug_binding = node_binding(
    target=DrugNode,
    rows=OnsidesHighConfidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.ingredient_id.alter_rows().drop_null(),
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
            sources=value_expression(["onsides"]),

            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="onsides_drug",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The onsides_high_confidence relation fulfils the drug record use "
                "as the pharmacological entity a consumer traverses to: each "
                "onsides_high_confidence row supplies one drug node keyed by its "
                "RxNorm ingredient identifier, covering every ingredient the file "
                "names, and a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The key is an RxNorm ingredient id, a different space from "
                        "the ChEMBL key of the Open Targets drug records, and the "
                        "file states no ingredient name, so the label is absent; "
                        "this record exists so a drug-phenotype edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One OnSIDES ingredient row produces one drug node."),),
        ),
    ),
)

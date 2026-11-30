"""Bind the DrugCentral descriptors to the drug record."""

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
from project.relation.derived.drugcentral_attributes.relation import (
    DrugcentralAttributes,
)


def _null_str():
    return value_expression(None, logical_type=NullableType(STR))


def _null_strings():
    return value_expression(None, logical_type=NullableType(ArrayType(STR)))


def _null_bool():
    return value_expression(None, logical_type=NullableType(BOOL))


def _null_int():
    return value_expression(None, logical_type=NullableType(INT))


def _null_float():
    return value_expression(None, logical_type=NullableType(FLOAT))


drugcentral_drug_binding = node_binding(
    target=DrugNode,
    rows=DrugcentralAttributes.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.drug_id.alter_rows().drop_null(),
        properties=DrugNode(
            accession_numbers=value_expression(None, logical_type=NullableType(STR)),
            source_ids=value_expression(None, logical_type=NullableType(STR)),
            name=_null_str(),
            sources=value_expression(["drugcentral"]),
            inchi_key=_null_str(),
            type=_null_str(),
            synonyms=_null_strings(),
            description=_null_str(),
            canonical_smiles=_null_str(),
            black_box_warning=_null_bool(),
            year_of_first_approval=_null_int(),
            maximum_clinical_trial_phase=_null_float(),
            has_been_withdrawn=_null_bool(),
            is_approved=_null_bool(),
            trade_names=_null_strings(),
            unique_ingredient_identifier=value_expression(None, logical_type=NullableType(STR)),
            struct_id=row.struct_id,
            cd_id=row.cd_id,
            cd_formula=row.cd_formula,
            cd_mol_weight=row.cd_mol_weight,
            calculated_log_p=row.calculated_log_p,
            alogs=row.alogs,
            chemical_abstracts_service_number=row.chemical_abstracts_service_number,
            tpsa=row.tpsa,
            lipinski=row.lipinski,
            number_of_formulations=row.number_of_formulations,
            mrdef=row.mrdef,
            enhanced_stereo=row.enhanced_stereo,
            aromatic_carbons=row.aromatic_carbons,
            sp_count=row.sp_count,
            halogen_count=row.halogen_count,
            rotatable_bonds=row.rotatable_bonds,
            o_n=row.o_n,
            oh_nh=row.oh_nh,
            inchi=row.inchi,
            rgb=row.rgb,
            fda_labels=row.fda_labels,
            status=row.status,
        ),
    ),
    name="drugcentral_drug",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugcentral_attributes relation fulfils the drug record use as "
                "the chemical entity a consumer traverses to: each "
                "drugcentral_attributes row supplies one drug node keyed by its "
                "ChEMBL identifier, carrying the structural descriptors the archive "
                "states, covering every structure that states a ChEMBL identifier.",
                limitations=(
                    Limitation(
                        "A structure without a ChEMBL identifier supplies no node "
                        "here; its descriptors are not published under a guessed key."
                    ),
                ),
            ),
            claims=(Claim("One DrugCentral structure produces one drug node."),),
        ),
    ),
)

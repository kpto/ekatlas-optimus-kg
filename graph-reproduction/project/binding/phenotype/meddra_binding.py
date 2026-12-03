"""Bind the MedDRA terms to the phenotype record."""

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

from ekatlas.kernel import ArrayType, NullableType, STR

from project.graph.phenotype.node import PhenotypeNode
from project.relation.source.onsides_meddra_terms import OnsidesMeddraTerms


meddra_phenotype_binding = node_binding(
    target=PhenotypeNode,
    rows=OnsidesMeddraTerms.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.meddra_id.alter_rows().drop_null(),
        properties=PhenotypeNode(
            exact_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            related_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            narrow_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            broad_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            description=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            code=value_expression(None, logical_type=NullableType(STR)),
            obsolete_terms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            type=row.meddra_term_type,
            umls_cui=value_expression(None, logical_type=NullableType(STR)),
            concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            concept_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_full_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            cui_semantic_type=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["onsides"]),
name=row.meddra_name),
    ),
    name="onsides_meddra_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The onsides_meddra_terms relation fulfils the phenotype record "
                "use as the adverse-effect feature a consumer traverses to: each "
                "onsides_meddra_terms row supplies one phenotype node keyed by its "
                "MedDRA identifier, covering every term the vocabulary states, and "
                "a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "A MedDRA term is a separate record from any HPO term with "
                        "a similar label."
                    ),
                ),
            ),
            claims=(Claim("One MedDRA term row produces one phenotype node."),),
        ),
    ),
)

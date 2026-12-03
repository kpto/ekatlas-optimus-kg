"""Bind the OnSIDES adverse effects to the phenotype record."""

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
from ekatlas.kernel import ArrayType, NullableType, STR

from project.graph.phenotype.node import PhenotypeNode
from project.relation.source.onsides_high_confidence import OnsidesHighConfidence


onsides_adverse_phenotype_binding = node_binding(
    target=PhenotypeNode,
    rows=OnsidesHighConfidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.effect_meddra_id.alter_rows().drop_null(),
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
            type=value_expression(None, logical_type=NullableType(STR)),
            umls_cui=value_expression(None, logical_type=NullableType(STR)),
            concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            concept_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_full_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            cui_semantic_type=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["onsides"]),

            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="onsides_adverse_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The onsides_high_confidence relation fulfils the phenotype record "
                "use as the adverse-effect feature a consumer traverses to: each "
                "onsides_high_confidence row supplies one phenotype node keyed by "
                "its MedDRA identifier, covering every effect the file names, and a "
                "row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The file states no effect label, so the name is absent; "
                        "this record exists so a drug-phenotype edge resolves where "
                        "the vocabulary extract omits the term."
                    ),
                ),
            ),
            claims=(Claim("One OnSIDES effect row produces one phenotype node."),),
        ),
    ),
)

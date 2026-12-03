"""Bind the DisGeNET rows to the disease record."""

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

from project.graph.disease.node import DiseaseNode
from project.relation.derived.disgenet_canonical.relation import DisgenetCanonical


disease_binding = node_binding(
    target=DiseaseNode,
    rows=DisgenetCanonical.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id,
        properties=DiseaseNode(
            description=value_expression(None, logical_type=NullableType(STR)),
            code=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            exact_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            related_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            narrow_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            broad_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_terms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            therapeutic_areas=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            umls_cui=value_expression(None, logical_type=NullableType(STR)),
            concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            concept_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_full_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            cui_semantic_type=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["disgenet"]),
name=row.disease_name),
    ),
    name="disgenet_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_canonical relation fulfils the disease record use as "
                "the clinical endpoint of a cross-domain connection: each "
                "disgenet_canonical row supplies one disease node keyed by the "
                "canonical identifier the disease crosswalk places it under (the "
                "Open Targets disease id where the UMLS xref resolves, its UMLS "
                "identifier otherwise), covering every disease the file names, and a "
                "row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "A disease the crosswalk does not resolve keeps its UMLS "
                        "identifier, so it remains a separate node from the "
                        "Open Targets-keyed diseases."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET row produces one disease node."),),
        ),
    ),
)

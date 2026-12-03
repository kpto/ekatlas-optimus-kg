"""Bind the CTD disease outcomes to the disease record."""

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
from project.relation.derived.ctd_canonical.relation import CtdCanonical


ctd_disease_binding = node_binding(
    target=DiseaseNode,
    rows=CtdCanonical.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id.alter_rows().drop_null(),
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
            sources=value_expression(["ctd", "mondo"]),
name=row.disease_name),
    ),
    name="ctd_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_canonical relation fulfils the disease record use as the "
                "clinical outcome a consumer traverses to: each ctd_canonical row "
                "supplies one disease node keyed by the disease class the ontology's "
                "MeSH crosswalk resolves its outcome to, carrying the ontology's "
                "source alongside the exposure source, covering every outcome the "
                "file links, and a row whose outcome the crosswalk does not resolve "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "Only outcomes the MeSH crosswalk places in the canonical "
                        "space produce a node here; an event whose disease is not "
                        "crosswalked keeps no disease node in this space."
                    ),
                ),
            ),
            claims=(Claim("One CTD event row with a resolved disease produces one disease node."),),
        ),
    ),
)

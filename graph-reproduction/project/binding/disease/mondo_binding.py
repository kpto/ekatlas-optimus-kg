"""Bind the disease ontology's classes to the disease record."""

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
from project.relation.derived.disease_mondo_terms.relation import (
    DiseaseMondoTerms,
)


mondo_disease_binding = node_binding(
    target=DiseaseNode,
    rows=DiseaseMondoTerms.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id.alter_rows().drop_null(),
        properties=DiseaseNode(
            description=row.description,
            code=value_expression(None, logical_type=NullableType(STR)),
            xrefs=row.xrefs,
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
            sources=value_expression(["mondo"]),
name=row.name),
    ),
    name="mondo_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disease_mondo_terms relation fulfils the disease record use as "
                "the clinical entity a consumer traverses to: each "
                "disease_mondo_terms row supplies one disease node keyed by the "
                "class identifier the exposure resolution places in the graph, "
                "carrying the ontology's label, definition and stated "
                "cross-references, covering every class the exposure outcome reaches.",
                limitations=(
                    Limitation(
                        "It supplies the ontology's vocabulary only for the classes "
                        "the exposure resolution reaches; a disease class the "
                        "register lists but no exposure resolves keeps the "
                        "register's vocabulary."
                    ),
                ),
            ),
            claims=(Claim("One resolved disease class produces one disease node."),),
        ),
    ),
)

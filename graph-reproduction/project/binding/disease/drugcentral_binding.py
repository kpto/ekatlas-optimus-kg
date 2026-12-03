"""Bind the DrugCentral disease concept attributes to the disease record."""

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
from project.relation.derived.drugcentral_disease_attributes.relation import (
    DrugcentralDiseaseAttributes,
)


drugcentral_disease_binding = node_binding(
    target=DiseaseNode,
    rows=DrugcentralDiseaseAttributes.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.node_id,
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
            umls_cui=row.umls_cui,
            concept_ids=row.concept_ids,
            concept_names=row.concept_names,
            snomed_concept_ids=row.snomed_concept_ids,
            snomed_full_names=row.snomed_full_names,
            cui_semantic_type=row.cui_semantic_type,
            sources=value_expression(["drugcentral"]),
name=value_expression(None, logical_type=NullableType(STR))),
    ),
    name="drugcentral_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugcentral_disease_attributes relation fulfils the disease "
                "record use as the clinical entity a consumer traverses to: each "
                "drugcentral_disease_attributes row supplies one disease node keyed "
                "by the canonical identifier the disease crosswalk places its concept "
                "under, carrying the UMLS, SNOMED and semantic-type vocabulary the "
                "archive states for that disease, covering every concept the "
                "crosswalk resolves.",
                limitations=(
                    Limitation(
                        "A disease whose relationships state no resolved UMLS "
                        "cross-reference carries none of these attributes and is not "
                        "supplied a node here."
                    ),
                ),
            ),
            claims=(Claim("One DrugCentral concept attribute row produces one disease node."),),
        ),
    ),
)

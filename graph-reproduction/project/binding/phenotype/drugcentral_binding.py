"""Bind the DrugCentral phenotype concept attributes to the phenotype record."""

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
from project.relation.derived.drugcentral_phenotype_attributes.relation import (
    DrugcentralPhenotypeAttributes,
)


drugcentral_phenotype_binding = node_binding(
    target=PhenotypeNode,
    rows=DrugcentralPhenotypeAttributes.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.node_id,
        properties=PhenotypeNode(
            description=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            code=value_expression(None, logical_type=NullableType(STR)),
            exact_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            related_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            narrow_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            broad_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_terms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            type=value_expression(None, logical_type=NullableType(STR)),
            umls_cui=row.umls_cui,
            concept_ids=row.concept_ids,
            concept_names=row.concept_names,
            snomed_concept_ids=row.snomed_concept_ids,
            snomed_full_names=row.snomed_full_names,
            cui_semantic_type=row.cui_semantic_type,
            sources=value_expression(["drugcentral"]),
name=value_expression(None, logical_type=NullableType(STR))),
    ),
    name="drugcentral_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The drugcentral_phenotype_attributes relation fulfils the phenotype "
                "record use as the observable feature a consumer traverses to: each "
                "drugcentral_phenotype_attributes row supplies one phenotype node "
                "keyed by the HPO term the phenotype crosswalk places its concept "
                "under, carrying the UMLS, SNOMED and semantic-type vocabulary the "
                "archive states for that phenotype, covering every concept the "
                "crosswalk resolves.",
                limitations=(
                    Limitation(
                        "A phenotype whose relationships state no resolved UMLS "
                        "cross-reference carries none of these attributes and is not "
                        "supplied a node here."
                    ),
                ),
            ),
            claims=(Claim("One DrugCentral concept attribute row produces one phenotype node."),),
        ),
    ),
)

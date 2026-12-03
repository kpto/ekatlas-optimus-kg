"""Bind the DisGeNET phenotype rows to the phenotype record."""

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
from project.relation.derived.disgenet_phenotype_canonical.relation import (
    DisgenetPhenotypeCanonical,
)


disgenet_phenotype_binding = node_binding(
    target=PhenotypeNode,
    rows=DisgenetPhenotypeCanonical.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id,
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
            sources=value_expression(["disgenet"]),
name=row.disease_name),
    ),
    name="disgenet_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The disgenet_phenotype_canonical relation fulfils the phenotype "
                "record use as the observable feature a consumer traverses to: each "
                "disgenet_phenotype_canonical row supplies one phenotype node keyed "
                "by the HPO identifier the phenotype crosswalk resolves its UMLS "
                "cross-reference to, or its UMLS identifier where none is stated, "
                "covering every phenotype the file names.",
                limitations=(
                    Limitation(
                        "A phenotype the HPO crosswalk does not resolve keeps its "
                        "UMLS identifier and remains a separate node from the HPO "
                        "terms; this record exists so a phenotype-gene edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One DisGeNET phenotype row produces one phenotype node."),),
        ),
    ),
)

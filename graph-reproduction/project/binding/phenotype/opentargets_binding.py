"""Bind the Open Targets phenotype branch to the phenotype record."""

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
from project.relation.derived.ot_disease_phenotype_branch.relation import (
    OpenTargetsDiseasePhenotypeBranch,
)


opentargets_phenotype_binding = node_binding(
    target=PhenotypeNode,
    rows=OpenTargetsDiseasePhenotypeBranch.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id,
        properties=PhenotypeNode(
            exact_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            related_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            narrow_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            broad_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            description=value_expression(None, logical_type=NullableType(STR)),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            ontology=value_expression(None, logical_type=NullableType(STR)),
            code=row.code,
            obsolete_terms=row.obsolete_terms,
            obsolete_xrefs=row.obsolete_xrefs,
            type=value_expression(None, logical_type=NullableType(STR)),
            umls_cui=value_expression(None, logical_type=NullableType(STR)),
            concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            concept_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_full_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            cui_semantic_type=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["open_targets"]),
name=value_expression(None, logical_type=NullableType(STR))),
    ),
    name="opentargets_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_disease_phenotype_branch relation fulfils the phenotype "
                "record use as the observable feature a consumer traverses to: each "
                "ot_disease_phenotype_branch row supplies one phenotype node keyed "
                "by the HP CURIE it denotes, carrying the code and obsolete keys the "
                "platform states for that concept; the label and description come "
                "from the ontology term the same key names.",
                limitations=(
                    Limitation(
                        "The platform states no phenotype label or description in "
                        "this branch, so those remain with the ontology term; this "
                        "row exists so the platform's code and obsolete keys reach "
                        "the record."
                    ),
                ),
            ),
            claims=(Claim("One phenotype-branch row produces one phenotype node."),),
        ),
    ),
)

"""Bind the Open Targets diseases to the disease record."""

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
from project.relation.derived.ot_disease_disease_branch.relation import (
    OpenTargetsDiseaseDiseaseBranch,
)


opentargets_disease_binding = node_binding(
    target=DiseaseNode,
    rows=OpenTargetsDiseaseDiseaseBranch.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=DiseaseNode(
            description=row.description,
            code=row.code,
            xrefs=row.db_xrefs,
            exact_synonyms=row.synonyms.extract(lambda s: s.exact),
            related_synonyms=row.synonyms.extract(lambda s: s.related),
            narrow_synonyms=row.synonyms.extract(lambda s: s.narrow),
            broad_synonyms=row.synonyms.extract(lambda s: s.broad),
            obsolete_terms=row.obsolete_terms,
            obsolete_xrefs=row.obsolete_xrefs,
            therapeutic_areas=row.therapeutic_areas,
            umls_cui=value_expression(None, logical_type=NullableType(STR)),
            concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            concept_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_concept_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            snomed_full_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            cui_semantic_type=value_expression(None, logical_type=NullableType(STR)),
            sources=value_expression(["open_targets"]),
name=row.name),
    ),
    name="opentargets_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_disease_disease_branch relation fulfils the disease record "
                "use as the clinical endpoint of a cross-domain connection: each "
                "ot_disease_disease_branch row supplies one disease node keyed by "
                "its Open Targets identifier, covering every disease the register "
                "states outside the phenotype, process and anatomy namespaces, and "
                "a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "A disease whose xrefs do not state a UMLS identifier is not "
                        "joined to a UMLS-keyed source; its node is its own, and the "
                        "phenotype, process and anatomy branches of the register "
                        "supply their own records."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets disease row produces one disease node."),),
        ),
    ),
)

"""Bind the named adverse-effect terms to the phenotype record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.phenotype.node import PhenotypeNode
from project.relation.derived.adverse_effect_terms.relation import (
    AdverseEffectTerms,
)


adverse_effect_binding = node_binding(
    target=PhenotypeNode,
    rows=AdverseEffectTerms.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.effect_id.alter_rows().drop_null(),
        properties=PhenotypeNode(name=row.effect_name),
    ),
    name="onsides_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The adverse_effect_terms relation fulfils the phenotype record use "
                "as the reported reaction a drug is associated with: each "
                "adverse_effect_terms row supplies one phenotype node keyed by its "
                "MedDRA identifier, covering every term the reaction list names; a "
                "row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "MedDRA terms remain separate records from HPO and UMLS "
                        "phenotypes; they are not merged by meaning."
                    ),
                    Limitation(
                        "The name is absent when the MedDRA vocabulary names none."
                    ),
                ),
            ),
            claims=(
                Claim("One adverse_effect_terms row produces one phenotype node."),
            ),
        ),
    ),
)

"""Bind the HPO terms to the phenotype record."""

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

from project.graph.phenotype.node import PhenotypeNode
from project.relation.source.hp_terms import HpTerms


phenotype_binding = node_binding(
    target=PhenotypeNode,
    rows=HpTerms.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=PhenotypeNode(
            exact_synonyms=row.exact_synonyms,
            related_synonyms=row.related_synonyms,
            narrow_synonyms=row.narrow_synonyms,
            broad_synonyms=row.broad_synonyms,
            description=row.definition,
            xrefs=row.xrefs,
            ontology=value_expression("HPO"),
            sources=value_expression(["hp"]),
name=row.label),
    ),
    name="hp_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The hp_terms relation fulfils the phenotype record use as the "
                "observable feature a consumer traverses to: each hp_terms row "
                "supplies one phenotype node keyed by its identifier, covering "
                "every class the ontology states, and a row with a blank "
                "identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The file also holds classes imported from other "
                        "ontologies; their identifiers state a namespace outside "
                        "HPO."
                    ),
                ),
            ),
            claims=(Claim("One HPO term row produces one phenotype node."),),
        ),
    ),
)

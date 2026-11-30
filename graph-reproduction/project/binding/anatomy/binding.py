"""Bind the anatomy terms to the anatomy record."""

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

from project.graph.anatomy.node import AnatomyNode
from project.relation.source.uberon_terms import UberonTerms


anatomy_binding = node_binding(
    target=AnatomyNode,
    rows=UberonTerms.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=AnatomyNode(
            ontology=row.id.alter_rows().drop_null().before_separator(":"),
            definition=row.definition,
            xrefs=row.xrefs,
            synonyms=row.synonyms,
            sources=value_expression(["uberon"]),
name=row.label),
    ),
    name="uberon_anatomy",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The uberon_terms relation fulfils the anatomy record use as the "
                "tissue a consumer traverses to: each uberon_terms row supplies "
                "one anatomy node keyed by its UBERON or CL identifier, covering "
                "every class the human view states, and a row with a blank "
                "identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The key states the ontology (UBERON or CL); the two are "
                        "not merged into one namespace."
                    ),
                ),
            ),
            claims=(Claim("One Uberon class row produces one anatomy node."),),
        ),
    ),
)

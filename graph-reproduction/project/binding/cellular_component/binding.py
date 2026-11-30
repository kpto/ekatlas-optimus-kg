"""Bind the GO component terms to the cellular-component record."""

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

from project.graph.cellular_component.node import CellularComponentNode
from project.relation.source.go_terms import GoTerms


cellular_component_binding = node_binding(
    target=CellularComponentNode,
    rows=GoTerms.row_source().where(
        lambda term: term.namespace.alter_rows().drop_null()
        .equals("cellular_component")
    ),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=CellularComponentNode(
            definition=row.definition,
            xrefs=row.xrefs,
            synonyms=row.synonyms,
            ontology=row.namespace,
            sources=value_expression(["go"]),
name=row.label),
    ),
    name="go_cellular_component",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_terms relation fulfils the cellular-component record use "
                "as the location a consumer traverses to: each go_terms row in the "
                "component namespace supplies one cellular-component node keyed by "
                "its GO identifier, covering every component class, and a row in "
                "another namespace or with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "Localization is asserted at the granularity the ontology "
                        "states, not a resolved structure."
                    ),
                ),
            ),
            claims=(Claim("One component-namespace GO term produces one node."),),
        ),
    ),
)

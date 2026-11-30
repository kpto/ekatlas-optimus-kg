"""Bind the GO function terms to the molecular-function record."""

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

from project.graph.molecular_function.node import MolecularFunctionNode
from project.relation.source.go_terms import GoTerms


molecular_function_binding = node_binding(
    target=MolecularFunctionNode,
    rows=GoTerms.row_source().where(
        lambda term: term.namespace.alter_rows().drop_null()
        .equals("molecular_function")
    ),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=MolecularFunctionNode(
            definition=row.definition,
            xrefs=row.xrefs,
            synonyms=row.synonyms,
            ontology=row.namespace,
            sources=value_expression(["go"]),
name=row.label),
    ),
    name="go_molecular_function",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_terms relation fulfils the molecular-function record use "
                "as the activity a consumer traverses to: each go_terms row in the "
                "function namespace supplies one molecular-function node keyed by "
                "its GO identifier, covering every function class, and a row in "
                "another namespace or with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "A function term describes a capability, not a measured "
                        "activity in a context."
                    ),
                ),
            ),
            claims=(Claim("One function-namespace GO term produces one node."),),
        ),
    ),
)

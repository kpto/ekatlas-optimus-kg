"""Bind the GO process terms to the biological-process record."""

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

from project.graph.biological_process.node import BiologicalProcessNode
from project.relation.source.go_terms import GoTerms


biological_process_binding = node_binding(
    target=BiologicalProcessNode,
    rows=GoTerms.row_source().where(
        lambda term: term.namespace.alter_rows().drop_null()
        .equals("biological_process")
    ),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=BiologicalProcessNode(
            definition=row.definition,
            xrefs=row.xrefs,
            synonyms=row.synonyms,
            ontology=row.namespace,
            code=value_expression(None, logical_type=NullableType(STR)),
            obsolete_terms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            sources=value_expression(["go"]),
name=row.label),
    ),
    name="go_biological_process",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_terms relation fulfils the biological-process record use "
                "as the process a consumer traverses to: each go_terms row in the "
                "process namespace supplies one biological-process node keyed by "
                "its GO identifier, covering every process class, and a row in "
                "another namespace or with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The namespace is the one the ontology states for the "
                        "class; it is not inferred from the identifier."
                    ),
                ),
            ),
            claims=(
                Claim("One process-namespace GO term produces one node."),
            ),
        ),
    ),
)

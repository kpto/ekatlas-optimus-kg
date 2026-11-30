"""Bind the GO function is_a edges to the molecular-function-function edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecular_function.is_a__molecular_function import (
    MolecularFunctionMolecularFunctionEdge,
)
from project.relation.derived.go_is_a_edges.relation import GoIsAEdges


molecular_function_molecular_function_binding = edge_binding(
    target=MolecularFunctionMolecularFunctionEdge,
    rows=GoIsAEdges.row_source().where(
        lambda row: row.namespace.alter_rows().drop_null()
        .equals("molecular_function")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.subject.alter_rows().drop_null().append("::MFN-MFN::").append(
            row.obj.alter_rows().drop_null()
        ),
        source_build_key=row.subject.alter_rows().drop_null(),
        target_build_key=row.obj.alter_rows().drop_null(),
        properties=MolecularFunctionMolecularFunctionEdge(
            relation=value_expression("IS_A"),
            sources=value_expression(["go"]),
            relation_assertions=value_expression(["go"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="go_molecular_function_molecular_function",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The go_is_a_edges relation fulfils the MFN-MFN use as the "
                "classification a consumer follows from a molecular function to a "
                "broader function: each go_is_a_edges row in the function namespace "
                "supplies one function-to-function edge keyed by the child and "
                "parent GO identifiers, covering every is_a assertion the ontology "
                "states.",
                limitations=(
                    Limitation(
                        "The edge is a classification within one ontology, not a "
                        "mechanistic step."
                    ),
                ),
            ),
            claims=(Claim("One function is_a edge produces one edge."),),
        ),
    ),
)

"""Bind the Reactome pathways to the pathway record."""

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

from project.graph.pathway.node import PathwayNode
from project.relation.source.reactome_pathways import ReactomePathways


pathway_binding = node_binding(
    target=PathwayNode,
    rows=ReactomePathways.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.stable_id.alter_rows().drop_null(),
        properties=PathwayNode(
            species=row.species,
            sources=value_expression(["reactome"]),
name=row.name),
    ),
    name="reactome_pathway",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The reactome_pathways relation fulfils the pathway record use as "
                "the process a consumer traverses to: each reactome_pathways row "
                "supplies one pathway node keyed by its Reactome stable "
                "identifier, covering every pathway the file names across species, "
                "and a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The register covers every species; a pathway that is not "
                        "human is present under its own identifier."
                    ),
                ),
            ),
            claims=(Claim("One Reactome pathway row produces one pathway node."),),
        ),
    ),
)

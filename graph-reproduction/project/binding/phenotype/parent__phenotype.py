"""Bind the HPO is_a edges to the phenotype-phenotype edge."""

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

from project.graph.phenotype.parent__phenotype import PhenotypePhenotypeEdge
from project.relation.source.hp_relations import HpRelations


phenotype_phenotype_binding = edge_binding(
    target=PhenotypePhenotypeEdge,
    rows=HpRelations.row_source().where(
        lambda row: row.pred.alter_rows().drop_null().equals("is_a")
    ),
    bind=lambda row: EdgeValues(
        build_key=row.obj.alter_rows().drop_null().append("::PHE-PHE::").append(
            row.subject.alter_rows().drop_null()
        ),
        source_build_key=row.obj.alter_rows().drop_null(),
        target_build_key=row.subject.alter_rows().drop_null(),
        properties=PhenotypePhenotypeEdge(
            relation=value_expression("PARENT"),
            sources=value_expression(["hp"]),
            relation_assertions=value_expression(["hp"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="hp_phenotype_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The hp_relations relation fulfils the PHE-PHE use as the "
                "classification a consumer follows from a phenotype to its parent: "
                "each hp_relations is_a row supplies one phenotype-to-phenotype "
                "edge keyed by the child and parent identifiers, covering every "
                "is_a assertion the ontology states.",
                limitations=(
                    Limitation(
                        "Only is_a assertions are carried; part_of and other "
                        "relations the ontology states are not a parent edge."
                    ),
                ),
            ),
            claims=(Claim("One HPO is_a row produces one phenotype-to-phenotype edge."),),
        ),
    ),
)

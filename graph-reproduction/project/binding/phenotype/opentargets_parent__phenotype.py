"""Bind the Open Targets phenotype parents to the phenotype-phenotype edge."""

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
from project.relation.derived.ot_phenotype_parent_edges.relation import (
    OpenTargetsPhenotypeParentEdges,
)


opentargets_phenotype_phenotype_binding = edge_binding(
    target=PhenotypePhenotypeEdge,
    rows=OpenTargetsPhenotypeParentEdges.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.parent_id.append("::PHE-PHE::").append(row.phenotype_id),
        source_build_key=row.parent_id,
        target_build_key=row.phenotype_id,
        properties=PhenotypePhenotypeEdge(
            relation=value_expression("PARENT"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(False),
        ),
    ),
    name="opentargets_phenotype_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_phenotype_parent_edges relation fulfils the PHE-PHE use as "
                "the classification a consumer follows from a phenotype to its "
                "parent: each ot_phenotype_parent_edges row supplies one "
                "phenotype-to-phenotype edge keyed by the child and parent "
                "identifiers, covering every phenotype parent the platform states "
                "beyond the ontology release.",
                limitations=(
                    Limitation(
                        "The platform's parent link is a classification within its "
                        "phenotype branch, not a cross-domain association; where the "
                        "ontology states the same link, the edge carries the union "
                        "of the contributing sources."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One platform phenotype parent row produces one "
                    "phenotype-to-phenotype edge."
                ),
            ),
        ),
    ),
)

"""Design C: the reproduction's graph declaration.

The reproduction of OptimusKG's canonicalization. One graph, all ten node types
and all twenty-seven edge families, rooted on making the pinned sources jointly
addressable in one identity, relation and schema space. The equivalences that
create that space are declared, not hidden.
"""

from ekatlas import Claim, Graph, GraphOptions, Limitation, Meaning, Purpose


class OptimusKgGraph(Graph):

    options = GraphOptions(
        name="optimus_kg",
        meaning=Meaning(
            purpose=Purpose(
                "Make the assertions of the pinned biomedical sources jointly "
                "addressable in one identity, relation and schema space — one key "
                "per entity, at most one edge per pair, one schema per property — so "
                "a cross-source question can be asked and counted without "
                "re-harmonizing the sources; the equivalences this applies are "
                "declared and judgeable.",
                limitations=(
                    Limitation(
                        "An equivalence is a claim, not a fact: where two accessions "
                        "are merged the merge can be wrong, and where they are not "
                        "merged the omission can be wrong."
                    ),
                    Limitation(
                        "Unmapped identifiers stay in their native space; a gene or "
                        "disease the declared crosswalks do not cover keeps its "
                        "source identifier, so its connections do not join the "
                        "canonical ones."
                    ),
                    Limitation(
                        "The canonical relation is one representative: where sources "
                        "assert the same connection differently the edge keeps one "
                        "relation, and a disagreement is flagged rather than "
                        "adjudicated."
                    ),
                    Limitation(
                        "A connection is not a mechanism and not a cause; agreement "
                        "between sources is not confirmation, and a missing path "
                        "means no source asserted a connection."
                    ),
                    Limitation(
                        "The graph is human-context only and covers the pinned "
                        "releases only."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "Every node is a controlled identifier from a Biolink-namespaced "
                    "vocabulary, or it is absent from the graph."
                ),
                Claim(
                    "Entities are keyed in one identity space: a gene by its Ensembl "
                    "identifier where a declared crosswalk places it there, and a "
                    "disease by its Open Targets disease identifier where one does."
                ),
                Claim(
                    "Every edge is one per ordered endpoint pair and label: where "
                    "several sources assert the same pair the edge carries the "
                    "lowest-priority representative relation, the union of the "
                    "contributing sources, every retained source-relation assertion, "
                    "and a flag when two mutually-exclusive relations are present."
                ),
            ),
        ),
    )

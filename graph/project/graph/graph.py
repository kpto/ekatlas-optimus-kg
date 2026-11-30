"""Design A: the full-scope graph declaration.

The faithful re-expression of OptimusKG's own purpose. One graph, all ten node
types and all twenty-seven edge families, rooted on cross-domain connection. Its
breadth is content for one use, not twenty-seven uses.
"""

from ekatlas import Claim, Graph, GraphOptions, Limitation, Meaning, Purpose


class OptimusKgGraph(Graph):

    options = GraphOptions(
        name="optimus_kg",
        meaning=Meaning(
            purpose=Purpose(
                "Answer, for any entity in this graph, which entities in other "
                "biomedical domains it is connected to and through what evidence, so "
                "a researcher or an agent can assemble cross-domain hypotheses that "
                "no single source supports alone.",
                limitations=(
                    Limitation(
                        "A connection is not a mechanism and not a cause; agreement "
                        "between sources is not confirmation."
                    ),
                    Limitation(
                        "Evidence strength is heterogeneous across sources and "
                        "domains and is not comparable between them."
                    ),
                    Limitation(
                        "Where sources disagree the edge keeps one deterministic "
                        "representative and flags the disagreement; it is not "
                        "adjudicated."
                    ),
                    Limitation(
                        "A missing path means no source asserted a connection, not "
                        "that no relationship exists."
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
                    "Every edge is at most one per ordered endpoint pair and label, "
                    "and carries the source assertions it was collapsed from."
                ),
            ),
        ),
    )

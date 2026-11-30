"""Design B: the bounded graph declaration.

One decision, one consumer: drug-disease evidence triage. The disagreement
between sources is the point, so it is the graph's subject rather than a
footnote on a merged edge.
"""

from ekatlas import Claim, Graph, GraphOptions, Limitation, Meaning, Purpose


class DrugDiseaseTriageGraph(Graph):

    options = GraphOptions(
        name="drug_disease_triage",
        meaning=Meaning(
            purpose=Purpose(
                "Answer, for a drug-disease pair, which independent sources assert an "
                "indication, a contraindication or an off-label use and with what "
                "support, so a translational analyst can decide which associations to "
                "investigate first.",
                limitations=(
                    Limitation(
                        "An indication is a source assertion, not clinical guidance; a "
                        "contraindication assertion is not a verdict."
                    ),
                    Limitation(
                        "The graph reports agreement and disagreement between sources; "
                        "it does not adjudicate them."
                    ),
                    Limitation(
                        "Scores from different sources are not comparable and are not "
                        "combined into one number."
                    ),
                    Limitation(
                        "A source absent from the graph is absent evidence, not "
                        "evidence of absence; the DrugBank and DrugCentral families are "
                        "declared absent pending licence and ingest."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "A drug-disease assertion is one claim about one drug and one "
                    "disease from one source, kept apart until compared."
                ),
                Claim("Every drug and disease is a controlled identifier."),
            ),
        ),
    )

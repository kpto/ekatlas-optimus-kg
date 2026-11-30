"""Bind the OnSIDES ingredient rows to the drug record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.drug.node import DrugNode
from project.relation.source.onsides_ingredients import OnsidesIngredients


ingredient_binding = node_binding(
    target=DrugNode,
    rows=OnsidesIngredients.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.rxnorm_id.alter_rows().drop_null(),
        properties=DrugNode(name=row.rxnorm_name),
    ),
    name="onsides_drug_ingredient",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The onsides_ingredients relation fulfils the drug record use as the "
                "ingredient whose safety the analyst weighs: each onsides_ingredients "
                "row supplies one drug node keyed by its RxNorm ingredient "
                "identifier, covering every ingredient the vocabulary names, and a "
                "row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "Its key is the RxNorm ingredient identifier, so it is not "
                        "crosswalked to the ChEMBL molecule of the same drug."
                    ),
                    Limitation(
                        "It lists every ingredient in the vocabulary, not only the "
                        "ingredients an adverse reaction names."
                    ),
                ),
            ),
            claims=(Claim("One OnSIDES ingredient row produces one drug node."),),
        ),
    ),
)

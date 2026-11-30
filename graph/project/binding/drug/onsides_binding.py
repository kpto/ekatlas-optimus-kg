"""Bind the OnSIDES RxNorm ingredients to the drug record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
    value_expression,
)
from ekatlas.kernel import STR, NullableType

from project.graph.drug.node import DrugNode
from project.relation.source.onsides_high_confidence import OnsidesHighConfidence


onsides_drug_binding = node_binding(
    target=DrugNode,
    rows=OnsidesHighConfidence.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.ingredient_id.alter_rows().drop_null(),
        properties=DrugNode(
            name=value_expression(None, logical_type=NullableType(STR))
        ),
    ),
    name="onsides_drug",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The onsides_high_confidence relation fulfils the drug record use "
                "as the pharmacological entity a consumer traverses to: each "
                "onsides_high_confidence row supplies one drug node keyed by its "
                "RxNorm ingredient identifier, covering every ingredient the file "
                "names, and a row with a blank identifier supplies no node.",
                limitations=(
                    Limitation(
                        "The key is an RxNorm ingredient id, a different space from "
                        "the ChEMBL key of the Open Targets drug records, and the "
                        "file states no ingredient name, so the label is absent; "
                        "this record exists so a drug-phenotype edge resolves."
                    ),
                ),
            ),
            claims=(Claim("One OnSIDES ingredient row produces one drug node."),),
        ),
    ),
)

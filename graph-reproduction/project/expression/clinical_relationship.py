"""The project's clinical-relationship operation: a source phrase to a relation.

DrugCentral names a clinical relationship in lowercase free text. This operation
maps the names the graph's drug connections state to their relation vocabulary
and returns an absent value for every other name, so an unmapped relationship is
not published under a guessed relation.
"""

from ekatlas import NullableType, STR
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)

CLINICAL_RELATIONSHIP = OperationSpec(
    name="clinical_relationship",
    arity=1,
    arguments=(
        ArgumentSpec(
            accepts=lambda logical_type: logical_type in (STR, NullableType(STR)),
            description="source relationship name",
        ),
    ),
    result_type=NullableType(STR),
)

clinical_relationship: Operation[..., str] = Operation(CLINICAL_RELATIONSHIP)

__all__ = ["CLINICAL_RELATIONSHIP", "clinical_relationship"]

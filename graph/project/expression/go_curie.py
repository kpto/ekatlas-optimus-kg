"""The project's GO-CURIE operation: one numeric term id to one GO CURIE.

A source that stores a Gene Ontology term as an unpadded number states the same
term as ``GO:0008217``; this operation is the single place that spelling is
recovered, so an identifier is translated once rather than per relation.
"""

from ekatlas import STR, Selection
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)

GO_CURIE = OperationSpec(
    name="go_curie",
    arity=1,
    arguments=(ArgumentSpec(expected=STR),),
    result_type=STR,
)

go_curie: Operation[[Selection[str]], str] = Operation(GO_CURIE)

__all__ = ["GO_CURIE", "go_curie"]

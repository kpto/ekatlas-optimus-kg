"""The project's trim operation: one identifier to its unpadded spelling.

A pinned source stores some identifiers in a fixed-width text column, so the
same NCBI id reaches the graph as ``"     8943"`` or ``"8943"`` depending on how
the reader infers the column. Trimming is the one place that spelling is
normalised, so an identity key is the same value on every source that states it.
"""

from ekatlas import STR, Selection
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)

TRIM_TEXT = OperationSpec(
    name="trim_text",
    arity=1,
    arguments=(ArgumentSpec(expected=STR),),
    result_type=STR,
)

trim_text: Operation[[Selection[str]], str] = Operation(TRIM_TEXT)

__all__ = ["TRIM_TEXT", "trim_text"]

"""The project's flatten operation: an array of arrays to one array of items.

A nested source states several evidence identifiers per reference and several
references per assertion. Flattening is the one value operation that turns the
nested arrays into the flat identifier list an edge property publishes; it does
not drop, sort or deduplicate an item.
"""

from ekatlas import Array, ArrayType, NullableType
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
)


def _flattened_type(types, parameters) -> ArrayType | NullableType:
    del parameters
    source = types[0]
    outer = source.value if isinstance(source, NullableType) else source
    if not isinstance(outer, ArrayType):
        raise TypeError("flatten_items requires an array argument")
    item = outer.item
    inner = item.value if isinstance(item, NullableType) else item
    if not isinstance(inner, ArrayType):
        raise TypeError("flatten_items requires an array of arrays")
    result = ArrayType(inner.item)
    return NullableType(result) if isinstance(source, NullableType) else result


FLATTEN_ITEMS = OperationSpec(
    name="flatten_items",
    arity=1,
    arguments=(
        ArgumentSpec(
            accepts=lambda logical_type: isinstance(
                logical_type.value
                if isinstance(logical_type, NullableType)
                else logical_type,
                ArrayType,
            ),
            description="array of arrays",
        ),
    ),
    result_type=_flattened_type,
)

flatten_items: Operation[..., Array[str]] = Operation(FLATTEN_ITEMS)

__all__ = ["FLATTEN_ITEMS", "flatten_items"]

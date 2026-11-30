"""Emit the project's ``flatten_items`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import EmissionContext, Operand


class FlattenItemsEmitter:
    """Flatten one array of arrays into one array of items."""

    operator = "flatten_items"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ) -> exp.Anonymous:
        del expression, context
        if len(operands) != 1:
            raise ValueError("flatten_items requires one argument")
        return exp.Anonymous(this="flatten", expressions=[operands[0].sql()])


__all__ = ["FlattenItemsEmitter"]

"""Emit the project's ``trim_text`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class TrimTextEmitter:
    """Strip leading and trailing whitespace from one identifier."""

    operator = "trim_text"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("trim_text requires one argument")
        return exp.Anonymous(this="trim", expressions=[operands[0].sql()])


__all__ = ["TrimTextEmitter"]

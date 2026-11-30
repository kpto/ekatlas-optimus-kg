"""Emit the project's ``go_curie`` operation as DuckDB SQL."""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import (
    EmissionContext,
    Operand,
)


class GoCurieEmitter:
    """Prefix a zero-padded seven-digit term number with ``GO:``."""

    operator = "go_curie"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ):
        del expression, context
        if len(operands) != 1:
            raise ValueError("go_curie requires one argument")
        padded = exp.Anonymous(
            this="lpad",
            expressions=[
                operands[0].sql(),
                exp.Literal.number(7),
                exp.Literal.string("0"),
            ],
        )
        return exp.Anonymous(
            this="concat",
            expressions=[exp.Literal.string("GO:"), padded],
        )


__all__ = ["GoCurieEmitter"]

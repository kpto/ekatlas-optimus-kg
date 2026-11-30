"""Emit the project's ``age_bucket`` operation as DuckDB SQL.

The rule is: a stated time value is returned only for the bucket its qualifier
names. ``mean`` covers the source's mean, average and geometric-mean spellings;
``median`` covers median; ``range`` requires two numeric bounds; ``open_range``
requires a comparison bound; and ``point`` requires a bare number with no
qualifier. A qualifier the rule does not name, or a value without a stated time
unit, returns no bucket.
"""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.languages.expressions.model.internal import (
    OperationExpressionDTO,
)
from ekatlas.distribution.modules.duckdb import EmissionContext, Operand


class AgeBucketEmitter:
    """Return the age value when it belongs to the requested bucket."""

    operator = "age_bucket"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ) -> exp.Case:
        if len(operands) != 3:
            raise ValueError("age_bucket requires age, qualifier and unit")
        if not isinstance(expression, OperationExpressionDTO):
            raise TypeError("age_bucket requires an operation expression")
        bucket = context.parameter(expression, "bucket")
        age, qualifier, unit = (operand.sql() for operand in operands)
        trimmed_age = exp.Anonymous(this="trim", expressions=[age])
        lowered = exp.Lower(this=exp.Anonymous(this="trim", expressions=[qualifier]))
        has_unit = exp.Not(
            this=exp.Is(this=unit, expression=exp.Null()),
        )
        numeric = r"^[0-9]+([.][0-9]+)?$"
        bounded = r"^[0-9]+([.][0-9]+)?\s*-\s*[0-9]+([.][0-9]+)?$"
        open_bound = r"^[<>]=?"
        if bucket == "mean":
            shape = exp.In(
                this=lowered,
                expressions=[
                    exp.Literal.string("mean"),
                    exp.Literal.string("average"),
                    exp.Literal.string("geometric mean"),
                ],
            )
        elif bucket == "median":
            shape = exp.EQ(this=lowered, expression=exp.Literal.string("median"))
        elif bucket == "range":
            shape = exp.And(
                this=exp.EQ(this=lowered, expression=exp.Literal.string("range")),
                expression=exp.Anonymous(
                    this="regexp_matches",
                    expressions=[trimmed_age, exp.Literal.string(bounded)],
                ),
            )
        elif bucket == "open_range":
            shape = exp.And(
                this=exp.EQ(this=lowered, expression=exp.Literal.string("range")),
                expression=exp.Anonymous(
                    this="regexp_matches",
                    expressions=[trimmed_age, exp.Literal.string(open_bound)],
                ),
            )
        elif bucket == "point":
            shape = exp.And(
                this=exp.Paren(this=exp.Or(
                    this=exp.Is(this=qualifier, expression=exp.Null()),
                    expression=exp.EQ(
                        this=lowered, expression=exp.Literal.string(""),
                    ),
                )),
                expression=exp.Anonymous(
                    this="regexp_matches",
                    expressions=[trimmed_age, exp.Literal.string(numeric)],
                ),
            )
        else:
            raise ValueError(f"unknown age bucket {bucket!r}")
        return exp.Case(
            ifs=[exp.If(this=exp.And(this=has_unit, expression=shape),
                        true=trimmed_age)],
            default=exp.Null(),
        )


__all__ = ["AgeBucketEmitter"]

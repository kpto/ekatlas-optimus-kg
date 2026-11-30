"""Emit the project's ``clinical_relationship`` operation as DuckDB SQL.

The three names the graph's drug connections state are mapped; every other
spelling, including DrugCentral's ``reduce``, yields no relation.
"""

from __future__ import annotations

from collections.abc import Sequence

from sqlglot import exp

from ekatlas.distribution.modules.duckdb import EmissionContext, Operand


class ClinicalRelationshipEmitter:
    """Map a source relationship phrase to the graph's relation vocabulary."""

    operator = "clinical_relationship"

    def emit(
        self,
        expression: object,
        operands: Sequence[Operand],
        context: EmissionContext,
    ) -> exp.Case:
        del expression, context
        if len(operands) != 1:
            raise ValueError("clinical_relationship requires one argument")
        name = exp.Lower(
            this=exp.Anonymous(this="trim", expressions=[operands[0].sql()])
        )
        return exp.Case(
            ifs=[
                exp.If(
                    this=exp.EQ(this=name.copy(),
                               expression=exp.Literal.string("indication")),
                    true=exp.Literal.string("INDICATION"),
                ),
                exp.If(
                    this=exp.EQ(this=name.copy(),
                               expression=exp.Literal.string("contraindication")),
                    true=exp.Literal.string("CONTRAINDICATION"),
                ),
                exp.If(
                    this=exp.EQ(this=name.copy(),
                               expression=exp.Literal.string("off-label")),
                    true=exp.Literal.string("OFF_LABEL_USE"),
                ),
            ],
            default=exp.Null(),
        )


__all__ = ["ClinicalRelationshipEmitter"]

"""The project's age-bucket operation: one stated age to the bucket it belongs to.

A study states an age value, a time unit and a qualifier. The qualifier says
whether the number is a mean, a median, a bounded range or an open-ended range;
a bare number with no qualifier is a point estimate. This operation keeps the
source's number unchanged and returns it only for the bucket the caller asks
for, so one stated value lands in exactly one bucket.
"""

from ekatlas import NullableType, STR
from ekatlas.distribution.languages.expressions import (
    ArgumentSpec,
    Operation,
    OperationSpec,
    ParameterSpec,
)

_AGE_TEXT = lambda logical_type: logical_type in (STR, NullableType(STR))


AGE_BUCKET = OperationSpec(
    name="age_bucket",
    arity=3,
    arguments=(
        ArgumentSpec(accepts=_AGE_TEXT, description="age value"),
        ArgumentSpec(accepts=_AGE_TEXT, description="age qualifier"),
        ArgumentSpec(accepts=_AGE_TEXT, description="age unit"),
    ),
    parameters=(
        ParameterSpec(
            "bucket",
            accepts=lambda value: value
            in {"mean", "median", "range", "point", "open_range"},
        ),
    ),
    result_type=NullableType(STR),
)

age_bucket: Operation[..., str] = Operation(AGE_BUCKET)

__all__ = ["AGE_BUCKET", "age_bucket"]

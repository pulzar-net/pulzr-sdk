from typing import Literal

AnalyticsResultUnitType0 = Literal["%", "min"]

ANALYTICS_RESULT_UNIT_TYPE_0_VALUES: set[AnalyticsResultUnitType0] = {
    "%",
    "min",
}


def check_analytics_result_unit_type_0(value: str) -> AnalyticsResultUnitType0:
    if value in ANALYTICS_RESULT_UNIT_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ANALYTICS_RESULT_UNIT_TYPE_0_VALUES!r}"
    )

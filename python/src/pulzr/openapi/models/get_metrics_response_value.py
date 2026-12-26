from typing import Literal

GetMetricsResponseValue = Literal["avg", "rate"]

GET_METRICS_RESPONSE_VALUE_VALUES: set[GetMetricsResponseValue] = {
    "avg",
    "rate",
}


def check_get_metrics_response_value(value: str) -> GetMetricsResponseValue:
    if value in GET_METRICS_RESPONSE_VALUE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_METRICS_RESPONSE_VALUE_VALUES!r}"
    )

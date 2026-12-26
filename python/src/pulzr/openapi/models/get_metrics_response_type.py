from typing import Literal

GetMetricsResponseType = Literal["counter", "gauge"]

GET_METRICS_RESPONSE_TYPE_VALUES: set[GetMetricsResponseType] = {
    "counter",
    "gauge",
}


def check_get_metrics_response_type(value: str) -> GetMetricsResponseType:
    if value in GET_METRICS_RESPONSE_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_METRICS_RESPONSE_TYPE_VALUES!r}"
    )

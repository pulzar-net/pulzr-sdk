from typing import Literal

GetMetricsQueryKind = Literal["device", "gateway"]

GET_METRICS_QUERY_KIND_VALUES: set[GetMetricsQueryKind] = {
    "device",
    "gateway",
}


def check_get_metrics_query_kind(value: str) -> GetMetricsQueryKind:
    if value in GET_METRICS_QUERY_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_METRICS_QUERY_KIND_VALUES!r}"
    )

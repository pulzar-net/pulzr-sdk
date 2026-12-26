from typing import Literal

GetMetricsKind = Literal["device", "gateway"]

GET_METRICS_KIND_VALUES: set[GetMetricsKind] = {
    "device",
    "gateway",
}


def check_get_metrics_kind(value: str) -> GetMetricsKind:
    if value in GET_METRICS_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_METRICS_KIND_VALUES!r}"
    )

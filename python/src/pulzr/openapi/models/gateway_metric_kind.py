from typing import Literal

GatewayMetricKind = Literal["ABSOLUTE", "COUNTER", "GAUGE"]

GATEWAY_METRIC_KIND_VALUES: set[GatewayMetricKind] = {
    "ABSOLUTE",
    "COUNTER",
    "GAUGE",
}


def check_gateway_metric_kind(value: str) -> GatewayMetricKind:
    if value in GATEWAY_METRIC_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_METRIC_KIND_VALUES!r}"
    )

from typing import Literal

GetGatewayMetricsAggregation = Literal["DAY", "HOUR", "MONTH"]

GET_GATEWAY_METRICS_AGGREGATION_VALUES: set[GetGatewayMetricsAggregation] = {
    "DAY",
    "HOUR",
    "MONTH",
}


def check_get_gateway_metrics_aggregation(value: str) -> GetGatewayMetricsAggregation:
    if value in GET_GATEWAY_METRICS_AGGREGATION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_METRICS_AGGREGATION_VALUES!r}"
    )

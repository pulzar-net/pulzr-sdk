from typing import Literal

GetGatewayMetricsQueryAggregation = Literal["DAY", "HOUR", "MONTH"]

GET_GATEWAY_METRICS_QUERY_AGGREGATION_VALUES: set[GetGatewayMetricsQueryAggregation] = {
    "DAY",
    "HOUR",
    "MONTH",
}


def check_get_gateway_metrics_query_aggregation(
    value: str,
) -> GetGatewayMetricsQueryAggregation:
    if value in GET_GATEWAY_METRICS_QUERY_AGGREGATION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_METRICS_QUERY_AGGREGATION_VALUES!r}"
    )

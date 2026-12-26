from typing import Literal

AnalyticsRequestMetric = Literal[
    "arrivalsByHour",
    "dwell",
    "occupancyByHour",
    "occupancyRate",
    "parking",
    "reporting",
    "stayLengths",
    "turnover",
]

ANALYTICS_REQUEST_METRIC_VALUES: set[AnalyticsRequestMetric] = {
    "arrivalsByHour",
    "dwell",
    "occupancyByHour",
    "occupancyRate",
    "parking",
    "reporting",
    "stayLengths",
    "turnover",
}


def check_analytics_request_metric(value: str) -> AnalyticsRequestMetric:
    if value in ANALYTICS_REQUEST_METRIC_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ANALYTICS_REQUEST_METRIC_VALUES!r}"
    )

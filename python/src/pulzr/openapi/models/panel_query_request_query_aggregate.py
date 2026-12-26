from typing import Literal

PanelQueryRequestQueryAggregate = Literal[
    "count",
    "last",
    "max",
    "mean",
    "median",
    "min",
    "p95",
    "rises",
    "sum",
    "timeWeighted",
]

PANEL_QUERY_REQUEST_QUERY_AGGREGATE_VALUES: set[PanelQueryRequestQueryAggregate] = {
    "count",
    "last",
    "max",
    "mean",
    "median",
    "min",
    "p95",
    "rises",
    "sum",
    "timeWeighted",
}


def check_panel_query_request_query_aggregate(
    value: str,
) -> PanelQueryRequestQueryAggregate:
    if value in PANEL_QUERY_REQUEST_QUERY_AGGREGATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PANEL_QUERY_REQUEST_QUERY_AGGREGATE_VALUES!r}"
    )

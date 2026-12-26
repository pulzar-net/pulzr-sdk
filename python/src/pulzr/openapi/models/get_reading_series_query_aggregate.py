from typing import Literal

GetReadingSeriesQueryAggregate = Literal["count", "last", "max", "mean", "min", "sum"]

GET_READING_SERIES_QUERY_AGGREGATE_VALUES: set[GetReadingSeriesQueryAggregate] = {
    "count",
    "last",
    "max",
    "mean",
    "min",
    "sum",
}


def check_get_reading_series_query_aggregate(
    value: str,
) -> GetReadingSeriesQueryAggregate:
    if value in GET_READING_SERIES_QUERY_AGGREGATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_READING_SERIES_QUERY_AGGREGATE_VALUES!r}"
    )

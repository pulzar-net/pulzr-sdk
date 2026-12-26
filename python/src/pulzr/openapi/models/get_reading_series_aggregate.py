from typing import Literal

GetReadingSeriesAggregate = Literal["count", "last", "max", "mean", "min", "sum"]

GET_READING_SERIES_AGGREGATE_VALUES: set[GetReadingSeriesAggregate] = {
    "count",
    "last",
    "max",
    "mean",
    "min",
    "sum",
}


def check_get_reading_series_aggregate(value: str) -> GetReadingSeriesAggregate:
    if value in GET_READING_SERIES_AGGREGATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_READING_SERIES_AGGREGATE_VALUES!r}"
    )

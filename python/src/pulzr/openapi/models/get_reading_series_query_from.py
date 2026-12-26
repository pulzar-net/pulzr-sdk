from typing import Literal

GetReadingSeriesQueryFrom = Literal[
    "now-1h", "now-24h", "now-30d", "now-6h", "now-7d", "now-90d"
]

GET_READING_SERIES_QUERY_FROM_VALUES: set[GetReadingSeriesQueryFrom] = {
    "now-1h",
    "now-24h",
    "now-30d",
    "now-6h",
    "now-7d",
    "now-90d",
}


def check_get_reading_series_query_from(value: str) -> GetReadingSeriesQueryFrom:
    if value in GET_READING_SERIES_QUERY_FROM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_READING_SERIES_QUERY_FROM_VALUES!r}"
    )

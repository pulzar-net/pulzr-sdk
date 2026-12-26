from typing import Literal

GetReadingSeriesFrom = Literal[
    "now-1h", "now-24h", "now-30d", "now-6h", "now-7d", "now-90d"
]

GET_READING_SERIES_FROM_VALUES: set[GetReadingSeriesFrom] = {
    "now-1h",
    "now-24h",
    "now-30d",
    "now-6h",
    "now-7d",
    "now-90d",
}


def check_get_reading_series_from(value: str) -> GetReadingSeriesFrom:
    if value in GET_READING_SERIES_FROM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_READING_SERIES_FROM_VALUES!r}"
    )

from typing import Literal

GetReadingSeriesQueryGroupBy = Literal["device", "none"]

GET_READING_SERIES_QUERY_GROUP_BY_VALUES: set[GetReadingSeriesQueryGroupBy] = {
    "device",
    "none",
}


def check_get_reading_series_query_group_by(value: str) -> GetReadingSeriesQueryGroupBy:
    if value in GET_READING_SERIES_QUERY_GROUP_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_READING_SERIES_QUERY_GROUP_BY_VALUES!r}"
    )

from typing import Literal

GetReadingSeriesGroupBy = Literal["device", "none"]

GET_READING_SERIES_GROUP_BY_VALUES: set[GetReadingSeriesGroupBy] = {
    "device",
    "none",
}


def check_get_reading_series_group_by(value: str) -> GetReadingSeriesGroupBy:
    if value in GET_READING_SERIES_GROUP_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_READING_SERIES_GROUP_BY_VALUES!r}"
    )

from typing import Literal

ReadingSeriesGroupBy = Literal["device", "none"]

READING_SERIES_GROUP_BY_VALUES: set[ReadingSeriesGroupBy] = {
    "device",
    "none",
}


def check_reading_series_group_by(value: str) -> ReadingSeriesGroupBy:
    if value in READING_SERIES_GROUP_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {READING_SERIES_GROUP_BY_VALUES!r}"
    )

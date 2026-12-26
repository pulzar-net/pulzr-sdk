from typing import Literal

ReadingSeriesKind = Literal["boolean", "number"]

READING_SERIES_KIND_VALUES: set[ReadingSeriesKind] = {
    "boolean",
    "number",
}


def check_reading_series_kind(value: str) -> ReadingSeriesKind:
    if value in READING_SERIES_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {READING_SERIES_KIND_VALUES!r}"
    )

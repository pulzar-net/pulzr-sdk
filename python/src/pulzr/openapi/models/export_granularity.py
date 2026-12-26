from typing import Literal

ExportGranularity = Literal["day", "hour"]

EXPORT_GRANULARITY_VALUES: set[ExportGranularity] = {
    "day",
    "hour",
}


def check_export_granularity(value: str) -> ExportGranularity:
    if value in EXPORT_GRANULARITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EXPORT_GRANULARITY_VALUES!r}"
    )

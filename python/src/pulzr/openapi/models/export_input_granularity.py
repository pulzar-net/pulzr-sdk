from typing import Literal

ExportInputGranularity = Literal["day", "hour"]

EXPORT_INPUT_GRANULARITY_VALUES: set[ExportInputGranularity] = {
    "day",
    "hour",
}


def check_export_input_granularity(value: str) -> ExportInputGranularity:
    if value in EXPORT_INPUT_GRANULARITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EXPORT_INPUT_GRANULARITY_VALUES!r}"
    )

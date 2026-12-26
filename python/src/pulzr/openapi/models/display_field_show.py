from typing import Literal

DisplayFieldShow = Literal["chart", "hidden", "value"]

DISPLAY_FIELD_SHOW_VALUES: set[DisplayFieldShow] = {
    "chart",
    "hidden",
    "value",
}


def check_display_field_show(value: str) -> DisplayFieldShow:
    if value in DISPLAY_FIELD_SHOW_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DISPLAY_FIELD_SHOW_VALUES!r}"
    )

from typing import Literal

ResultItemExceededItem = Literal["downlinks", "uplinkAirtime"]

RESULT_ITEM_EXCEEDED_ITEM_VALUES: set[ResultItemExceededItem] = {
    "downlinks",
    "uplinkAirtime",
}


def check_result_item_exceeded_item(value: str) -> ResultItemExceededItem:
    if value in RESULT_ITEM_EXCEEDED_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RESULT_ITEM_EXCEEDED_ITEM_VALUES!r}"
    )

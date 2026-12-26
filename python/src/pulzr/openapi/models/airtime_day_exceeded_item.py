from typing import Literal

AirtimeDayExceededItem = Literal["downlinks", "uplinkAirtime"]

AIRTIME_DAY_EXCEEDED_ITEM_VALUES: set[AirtimeDayExceededItem] = {
    "downlinks",
    "uplinkAirtime",
}


def check_airtime_day_exceeded_item(value: str) -> AirtimeDayExceededItem:
    if value in AIRTIME_DAY_EXCEEDED_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AIRTIME_DAY_EXCEEDED_ITEM_VALUES!r}"
    )

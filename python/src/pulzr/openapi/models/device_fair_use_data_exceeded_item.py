from typing import Literal

DeviceFairUseDataExceededItem = Literal["downlinks", "uplinkAirtime"]

DEVICE_FAIR_USE_DATA_EXCEEDED_ITEM_VALUES: set[DeviceFairUseDataExceededItem] = {
    "downlinks",
    "uplinkAirtime",
}


def check_device_fair_use_data_exceeded_item(
    value: str,
) -> DeviceFairUseDataExceededItem:
    if value in DEVICE_FAIR_USE_DATA_EXCEEDED_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_FAIR_USE_DATA_EXCEEDED_ITEM_VALUES!r}"
    )

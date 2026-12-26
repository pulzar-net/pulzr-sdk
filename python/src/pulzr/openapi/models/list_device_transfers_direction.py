from typing import Literal

ListDeviceTransfersDirection = Literal["incoming", "outgoing"]

LIST_DEVICE_TRANSFERS_DIRECTION_VALUES: set[ListDeviceTransfersDirection] = {
    "incoming",
    "outgoing",
}


def check_list_device_transfers_direction(value: str) -> ListDeviceTransfersDirection:
    if value in LIST_DEVICE_TRANSFERS_DIRECTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_DEVICE_TRANSFERS_DIRECTION_VALUES!r}"
    )

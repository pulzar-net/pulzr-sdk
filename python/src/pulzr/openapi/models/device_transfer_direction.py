from typing import Literal

DeviceTransferDirection = Literal["incoming", "outgoing"]

DEVICE_TRANSFER_DIRECTION_VALUES: set[DeviceTransferDirection] = {
    "incoming",
    "outgoing",
}


def check_device_transfer_direction(value: str) -> DeviceTransferDirection:
    if value in DEVICE_TRANSFER_DIRECTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TRANSFER_DIRECTION_VALUES!r}"
    )

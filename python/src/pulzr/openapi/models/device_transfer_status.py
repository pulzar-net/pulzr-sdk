from typing import Literal

DeviceTransferStatus = Literal[
    "accepted", "accepting", "cancelled", "declined", "expired", "failed", "offered"
]

DEVICE_TRANSFER_STATUS_VALUES: set[DeviceTransferStatus] = {
    "accepted",
    "accepting",
    "cancelled",
    "declined",
    "expired",
    "failed",
    "offered",
}


def check_device_transfer_status(value: str) -> DeviceTransferStatus:
    if value in DEVICE_TRANSFER_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TRANSFER_STATUS_VALUES!r}"
    )

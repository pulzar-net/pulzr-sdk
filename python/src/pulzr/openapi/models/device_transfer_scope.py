from typing import Literal

DeviceTransferScope = Literal["application", "device", "devices"]

DEVICE_TRANSFER_SCOPE_VALUES: set[DeviceTransferScope] = {
    "application",
    "device",
    "devices",
}


def check_device_transfer_scope(value: str) -> DeviceTransferScope:
    if value in DEVICE_TRANSFER_SCOPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TRANSFER_SCOPE_VALUES!r}"
    )

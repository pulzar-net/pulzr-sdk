from typing import Literal

DeviceTransportsItem = Literal["adapter", "ble", "ip", "lorawan", "simulated"]

DEVICE_TRANSPORTS_ITEM_VALUES: set[DeviceTransportsItem] = {
    "adapter",
    "ble",
    "ip",
    "lorawan",
    "simulated",
}


def check_device_transports_item(value: str) -> DeviceTransportsItem:
    if value in DEVICE_TRANSPORTS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TRANSPORTS_ITEM_VALUES!r}"
    )

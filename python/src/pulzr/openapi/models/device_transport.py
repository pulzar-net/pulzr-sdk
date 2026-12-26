from typing import Literal

DeviceTransport = Literal["adapter", "ble", "ip", "lorawan", "simulated"]

DEVICE_TRANSPORT_VALUES: set[DeviceTransport] = {
    "adapter",
    "ble",
    "ip",
    "lorawan",
    "simulated",
}


def check_device_transport(value: str) -> DeviceTransport:
    if value in DEVICE_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TRANSPORT_VALUES!r}"
    )

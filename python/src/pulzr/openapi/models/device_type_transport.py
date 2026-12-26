from typing import Literal

DeviceTypeTransport = Literal["ble", "lorawan"]

DEVICE_TYPE_TRANSPORT_VALUES: set[DeviceTypeTransport] = {
    "ble",
    "lorawan",
}


def check_device_type_transport(value: str) -> DeviceTypeTransport:
    if value in DEVICE_TYPE_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_TRANSPORT_VALUES!r}"
    )

from typing import Literal

DeviceTypeCreateTransport = Literal["ble", "lorawan"]

DEVICE_TYPE_CREATE_TRANSPORT_VALUES: set[DeviceTypeCreateTransport] = {
    "ble",
    "lorawan",
}


def check_device_type_create_transport(value: str) -> DeviceTypeCreateTransport:
    if value in DEVICE_TYPE_CREATE_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_CREATE_TRANSPORT_VALUES!r}"
    )

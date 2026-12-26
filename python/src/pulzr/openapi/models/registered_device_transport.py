from typing import Literal

RegisteredDeviceTransport = Literal["ble", "lorawan"]

REGISTERED_DEVICE_TRANSPORT_VALUES: set[RegisteredDeviceTransport] = {
    "ble",
    "lorawan",
}


def check_registered_device_transport(value: str) -> RegisteredDeviceTransport:
    if value in REGISTERED_DEVICE_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTERED_DEVICE_TRANSPORT_VALUES!r}"
    )

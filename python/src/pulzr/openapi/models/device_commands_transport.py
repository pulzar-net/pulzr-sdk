from typing import Literal

DeviceCommandsTransport = Literal["ble", "lorawan"]

DEVICE_COMMANDS_TRANSPORT_VALUES: set[DeviceCommandsTransport] = {
    "ble",
    "lorawan",
}


def check_device_commands_transport(value: str) -> DeviceCommandsTransport:
    if value in DEVICE_COMMANDS_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_COMMANDS_TRANSPORT_VALUES!r}"
    )

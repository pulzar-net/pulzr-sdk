from typing import Literal

DeviceCommandRole = Literal["operator", "owner"]

DEVICE_COMMAND_ROLE_VALUES: set[DeviceCommandRole] = {
    "operator",
    "owner",
}


def check_device_command_role(value: str) -> DeviceCommandRole:
    if value in DEVICE_COMMAND_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_COMMAND_ROLE_VALUES!r}"
    )

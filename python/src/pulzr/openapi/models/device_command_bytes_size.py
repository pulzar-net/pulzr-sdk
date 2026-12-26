from typing import Literal

DeviceCommandBytesSize = Literal[1, 2, 3, 4]

DEVICE_COMMAND_BYTES_SIZE_VALUES: set[DeviceCommandBytesSize] = {
    1,
    2,
    3,
    4,
}


def check_device_command_bytes_size(value: int) -> DeviceCommandBytesSize:
    if value in DEVICE_COMMAND_BYTES_SIZE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_COMMAND_BYTES_SIZE_VALUES!r}"
    )

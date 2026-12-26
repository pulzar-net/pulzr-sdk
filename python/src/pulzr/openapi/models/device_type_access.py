from typing import Literal

DeviceTypeAccess = Literal["edit", "own", "read", "use"]

DEVICE_TYPE_ACCESS_VALUES: set[DeviceTypeAccess] = {
    "edit",
    "own",
    "read",
    "use",
}


def check_device_type_access(value: str) -> DeviceTypeAccess:
    if value in DEVICE_TYPE_ACCESS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_ACCESS_VALUES!r}"
    )

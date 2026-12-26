from typing import Literal

DevicePathKind = Literal["lan", "own"]

DEVICE_PATH_KIND_VALUES: set[DevicePathKind] = {
    "lan",
    "own",
}


def check_device_path_kind(value: str) -> DevicePathKind:
    if value in DEVICE_PATH_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_PATH_KIND_VALUES!r}"
    )

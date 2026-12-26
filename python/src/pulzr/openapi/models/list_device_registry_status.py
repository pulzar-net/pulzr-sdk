from typing import Literal

ListDeviceRegistryStatus = Literal["claimed", "unclaimed", "withdrawn"]

LIST_DEVICE_REGISTRY_STATUS_VALUES: set[ListDeviceRegistryStatus] = {
    "claimed",
    "unclaimed",
    "withdrawn",
}


def check_list_device_registry_status(value: str) -> ListDeviceRegistryStatus:
    if value in LIST_DEVICE_REGISTRY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_DEVICE_REGISTRY_STATUS_VALUES!r}"
    )

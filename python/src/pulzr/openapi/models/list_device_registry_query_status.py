from typing import Literal

ListDeviceRegistryQueryStatus = Literal["claimed", "unclaimed", "withdrawn"]

LIST_DEVICE_REGISTRY_QUERY_STATUS_VALUES: set[ListDeviceRegistryQueryStatus] = {
    "claimed",
    "unclaimed",
    "withdrawn",
}


def check_list_device_registry_query_status(
    value: str,
) -> ListDeviceRegistryQueryStatus:
    if value in LIST_DEVICE_REGISTRY_QUERY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_DEVICE_REGISTRY_QUERY_STATUS_VALUES!r}"
    )

from typing import Literal

GetRepositoryDeviceSource = Literal["chirpstack", "matter", "ttn", "zigbee", "zwave"]

GET_REPOSITORY_DEVICE_SOURCE_VALUES: set[GetRepositoryDeviceSource] = {
    "chirpstack",
    "matter",
    "ttn",
    "zigbee",
    "zwave",
}


def check_get_repository_device_source(value: str) -> GetRepositoryDeviceSource:
    if value in GET_REPOSITORY_DEVICE_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_REPOSITORY_DEVICE_SOURCE_VALUES!r}"
    )

from typing import Literal

ListRepositoryDevicesSource = Literal["chirpstack", "matter", "ttn", "zigbee", "zwave"]

LIST_REPOSITORY_DEVICES_SOURCE_VALUES: set[ListRepositoryDevicesSource] = {
    "chirpstack",
    "matter",
    "ttn",
    "zigbee",
    "zwave",
}


def check_list_repository_devices_source(value: str) -> ListRepositoryDevicesSource:
    if value in LIST_REPOSITORY_DEVICES_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_REPOSITORY_DEVICES_SOURCE_VALUES!r}"
    )

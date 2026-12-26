from typing import Literal

SearchRepositoryDevicesSource = Literal[
    "chirpstack", "matter", "ttn", "zigbee", "zwave"
]

SEARCH_REPOSITORY_DEVICES_SOURCE_VALUES: set[SearchRepositoryDevicesSource] = {
    "chirpstack",
    "matter",
    "ttn",
    "zigbee",
    "zwave",
}


def check_search_repository_devices_source(value: str) -> SearchRepositoryDevicesSource:
    if value in SEARCH_REPOSITORY_DEVICES_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEARCH_REPOSITORY_DEVICES_SOURCE_VALUES!r}"
    )

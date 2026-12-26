from typing import Literal

AdoptRepositoryDeviceRequestSource = Literal[
    "chirpstack", "community", "matter", "ttn", "zigbee", "zwave"
]

ADOPT_REPOSITORY_DEVICE_REQUEST_SOURCE_VALUES: set[
    AdoptRepositoryDeviceRequestSource
] = {
    "chirpstack",
    "community",
    "matter",
    "ttn",
    "zigbee",
    "zwave",
}


def check_adopt_repository_device_request_source(
    value: str,
) -> AdoptRepositoryDeviceRequestSource:
    if value in ADOPT_REPOSITORY_DEVICE_REQUEST_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADOPT_REPOSITORY_DEVICE_REQUEST_SOURCE_VALUES!r}"
    )

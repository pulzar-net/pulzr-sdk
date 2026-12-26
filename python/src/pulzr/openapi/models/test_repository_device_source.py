from typing import Literal

TestRepositoryDeviceSource = Literal["chirpstack", "matter", "ttn", "zigbee", "zwave"]

TEST_REPOSITORY_DEVICE_SOURCE_VALUES: set[TestRepositoryDeviceSource] = {
    "chirpstack",
    "matter",
    "ttn",
    "zigbee",
    "zwave",
}


def check_test_repository_device_source(value: str) -> TestRepositoryDeviceSource:
    if value in TEST_REPOSITORY_DEVICE_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {TEST_REPOSITORY_DEVICE_SOURCE_VALUES!r}"
    )

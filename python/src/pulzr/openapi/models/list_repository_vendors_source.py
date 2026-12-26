from typing import Literal

ListRepositoryVendorsSource = Literal["chirpstack", "matter", "ttn", "zigbee", "zwave"]

LIST_REPOSITORY_VENDORS_SOURCE_VALUES: set[ListRepositoryVendorsSource] = {
    "chirpstack",
    "matter",
    "ttn",
    "zigbee",
    "zwave",
}


def check_list_repository_vendors_source(value: str) -> ListRepositoryVendorsSource:
    if value in LIST_REPOSITORY_VENDORS_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_REPOSITORY_VENDORS_SOURCE_VALUES!r}"
    )

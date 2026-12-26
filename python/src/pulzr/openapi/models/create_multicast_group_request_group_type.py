from typing import Literal

CreateMulticastGroupRequestGroupType = Literal["B", "C"]

CREATE_MULTICAST_GROUP_REQUEST_GROUP_TYPE_VALUES: set[
    CreateMulticastGroupRequestGroupType
] = {
    "B",
    "C",
}


def check_create_multicast_group_request_group_type(
    value: str,
) -> CreateMulticastGroupRequestGroupType:
    if value in CREATE_MULTICAST_GROUP_REQUEST_GROUP_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_MULTICAST_GROUP_REQUEST_GROUP_TYPE_VALUES!r}"
    )

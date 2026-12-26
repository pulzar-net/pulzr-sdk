from typing import Literal

CreateMulticastGroupResponseGroupType = Literal["B", "C"]

CREATE_MULTICAST_GROUP_RESPONSE_GROUP_TYPE_VALUES: set[
    CreateMulticastGroupResponseGroupType
] = {
    "B",
    "C",
}


def check_create_multicast_group_response_group_type(
    value: str,
) -> CreateMulticastGroupResponseGroupType:
    if value in CREATE_MULTICAST_GROUP_RESPONSE_GROUP_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_MULTICAST_GROUP_RESPONSE_GROUP_TYPE_VALUES!r}"
    )

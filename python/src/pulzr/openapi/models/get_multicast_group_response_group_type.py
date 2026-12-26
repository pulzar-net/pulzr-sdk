from typing import Literal

GetMulticastGroupResponseGroupType = Literal["B", "C"]

GET_MULTICAST_GROUP_RESPONSE_GROUP_TYPE_VALUES: set[
    GetMulticastGroupResponseGroupType
] = {
    "B",
    "C",
}


def check_get_multicast_group_response_group_type(
    value: str,
) -> GetMulticastGroupResponseGroupType:
    if value in GET_MULTICAST_GROUP_RESPONSE_GROUP_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_MULTICAST_GROUP_RESPONSE_GROUP_TYPE_VALUES!r}"
    )

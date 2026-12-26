from typing import Literal

CreateMulticastGroupResponseSchedulingType = Literal["delay", "gps_time"]

CREATE_MULTICAST_GROUP_RESPONSE_SCHEDULING_TYPE_VALUES: set[
    CreateMulticastGroupResponseSchedulingType
] = {
    "delay",
    "gps_time",
}


def check_create_multicast_group_response_scheduling_type(
    value: str,
) -> CreateMulticastGroupResponseSchedulingType:
    if value in CREATE_MULTICAST_GROUP_RESPONSE_SCHEDULING_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_MULTICAST_GROUP_RESPONSE_SCHEDULING_TYPE_VALUES!r}"
    )

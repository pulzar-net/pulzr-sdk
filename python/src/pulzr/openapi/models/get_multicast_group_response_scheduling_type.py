from typing import Literal

GetMulticastGroupResponseSchedulingType = Literal["delay", "gps_time"]

GET_MULTICAST_GROUP_RESPONSE_SCHEDULING_TYPE_VALUES: set[
    GetMulticastGroupResponseSchedulingType
] = {
    "delay",
    "gps_time",
}


def check_get_multicast_group_response_scheduling_type(
    value: str,
) -> GetMulticastGroupResponseSchedulingType:
    if value in GET_MULTICAST_GROUP_RESPONSE_SCHEDULING_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_MULTICAST_GROUP_RESPONSE_SCHEDULING_TYPE_VALUES!r}"
    )

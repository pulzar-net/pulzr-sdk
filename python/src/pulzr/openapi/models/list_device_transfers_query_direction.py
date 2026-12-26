from typing import Literal

ListDeviceTransfersQueryDirection = Literal["incoming", "outgoing"]

LIST_DEVICE_TRANSFERS_QUERY_DIRECTION_VALUES: set[ListDeviceTransfersQueryDirection] = {
    "incoming",
    "outgoing",
}


def check_list_device_transfers_query_direction(
    value: str,
) -> ListDeviceTransfersQueryDirection:
    if value in LIST_DEVICE_TRANSFERS_QUERY_DIRECTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_DEVICE_TRANSFERS_QUERY_DIRECTION_VALUES!r}"
    )

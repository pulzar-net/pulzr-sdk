from typing import Literal

ListAllDevicesResponseResultItemTransport = Literal["ble", "ip", "lorawan", "simulated"]

LIST_ALL_DEVICES_RESPONSE_RESULT_ITEM_TRANSPORT_VALUES: set[
    ListAllDevicesResponseResultItemTransport
] = {
    "ble",
    "ip",
    "lorawan",
    "simulated",
}


def check_list_all_devices_response_result_item_transport(
    value: str,
) -> ListAllDevicesResponseResultItemTransport:
    if value in LIST_ALL_DEVICES_RESPONSE_RESULT_ITEM_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ALL_DEVICES_RESPONSE_RESULT_ITEM_TRANSPORT_VALUES!r}"
    )

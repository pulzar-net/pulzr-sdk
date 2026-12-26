from typing import Literal

ResultItem3Transport = Literal["ble", "lorawan"]

RESULT_ITEM_3_TRANSPORT_VALUES: set[ResultItem3Transport] = {
    "ble",
    "lorawan",
}


def check_result_item_3_transport(value: str) -> ResultItem3Transport:
    if value in RESULT_ITEM_3_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RESULT_ITEM_3_TRANSPORT_VALUES!r}"
    )

from typing import Literal

GetGatewayRadiosResponseResultItemBus = Literal["lan", "uart", "usb"]

GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_BUS_VALUES: set[
    GetGatewayRadiosResponseResultItemBus
] = {
    "lan",
    "uart",
    "usb",
}


def check_get_gateway_radios_response_result_item_bus(
    value: str,
) -> GetGatewayRadiosResponseResultItemBus:
    if value in GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_BUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_BUS_VALUES!r}"
    )

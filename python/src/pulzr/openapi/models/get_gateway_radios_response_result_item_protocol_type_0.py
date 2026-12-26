from typing import Literal

GetGatewayRadiosResponseResultItemProtocolType0 = Literal[
    "ble", "thread", "zigbee", "zwave"
]

GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_PROTOCOL_TYPE_0_VALUES: set[
    GetGatewayRadiosResponseResultItemProtocolType0
] = {
    "ble",
    "thread",
    "zigbee",
    "zwave",
}


def check_get_gateway_radios_response_result_item_protocol_type_0(
    value: str,
) -> GetGatewayRadiosResponseResultItemProtocolType0:
    if value in GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_PROTOCOL_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_PROTOCOL_TYPE_0_VALUES!r}"
    )

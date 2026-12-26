from typing import Literal

SetGatewayBleSniffRequestHoursType0 = Literal[1, 6, 24, 168]

SET_GATEWAY_BLE_SNIFF_REQUEST_HOURS_TYPE_0_VALUES: set[
    SetGatewayBleSniffRequestHoursType0
] = {
    1,
    6,
    24,
    168,
}


def check_set_gateway_ble_sniff_request_hours_type_0(
    value: int,
) -> SetGatewayBleSniffRequestHoursType0:
    if value in SET_GATEWAY_BLE_SNIFF_REQUEST_HOURS_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_GATEWAY_BLE_SNIFF_REQUEST_HOURS_TYPE_0_VALUES!r}"
    )

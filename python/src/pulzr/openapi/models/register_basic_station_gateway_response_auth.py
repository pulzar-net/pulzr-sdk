from typing import Literal

RegisterBasicStationGatewayResponseAuth = Literal["certificate", "token"]

REGISTER_BASIC_STATION_GATEWAY_RESPONSE_AUTH_VALUES: set[
    RegisterBasicStationGatewayResponseAuth
] = {
    "certificate",
    "token",
}


def check_register_basic_station_gateway_response_auth(
    value: str,
) -> RegisterBasicStationGatewayResponseAuth:
    if value in REGISTER_BASIC_STATION_GATEWAY_RESPONSE_AUTH_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTER_BASIC_STATION_GATEWAY_RESPONSE_AUTH_VALUES!r}"
    )

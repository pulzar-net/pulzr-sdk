from typing import Literal

RegisterBasicStationGatewayRequestAuth = Literal["certificate", "token"]

REGISTER_BASIC_STATION_GATEWAY_REQUEST_AUTH_VALUES: set[
    RegisterBasicStationGatewayRequestAuth
] = {
    "certificate",
    "token",
}


def check_register_basic_station_gateway_request_auth(
    value: str,
) -> RegisterBasicStationGatewayRequestAuth:
    if value in REGISTER_BASIC_STATION_GATEWAY_REQUEST_AUTH_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTER_BASIC_STATION_GATEWAY_REQUEST_AUTH_VALUES!r}"
    )

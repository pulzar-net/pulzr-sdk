from typing import Literal

SetUpBasicStationRequestAuth = Literal["certificate", "token"]

SET_UP_BASIC_STATION_REQUEST_AUTH_VALUES: set[SetUpBasicStationRequestAuth] = {
    "certificate",
    "token",
}


def check_set_up_basic_station_request_auth(value: str) -> SetUpBasicStationRequestAuth:
    if value in SET_UP_BASIC_STATION_REQUEST_AUTH_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_UP_BASIC_STATION_REQUEST_AUTH_VALUES!r}"
    )

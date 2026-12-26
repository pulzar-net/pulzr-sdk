from typing import Literal

BasicStationStatusAuth = Literal["certificate", "token"]

BASIC_STATION_STATUS_AUTH_VALUES: set[BasicStationStatusAuth] = {
    "certificate",
    "token",
}


def check_basic_station_status_auth(value: str) -> BasicStationStatusAuth:
    if value in BASIC_STATION_STATUS_AUTH_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BASIC_STATION_STATUS_AUTH_VALUES!r}"
    )

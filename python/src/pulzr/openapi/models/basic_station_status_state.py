from typing import Literal

BasicStationStatusState = Literal["active", "revoked", "rotating"]

BASIC_STATION_STATUS_STATE_VALUES: set[BasicStationStatusState] = {
    "active",
    "revoked",
    "rotating",
}


def check_basic_station_status_state(value: str) -> BasicStationStatusState:
    if value in BASIC_STATION_STATUS_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BASIC_STATION_STATUS_STATE_VALUES!r}"
    )

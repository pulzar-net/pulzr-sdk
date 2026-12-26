from typing import Literal

BasicStationStatusConnectionState = Literal["connected", "disconnected", "never"]

BASIC_STATION_STATUS_CONNECTION_STATE_VALUES: set[BasicStationStatusConnectionState] = {
    "connected",
    "disconnected",
    "never",
}


def check_basic_station_status_connection_state(
    value: str,
) -> BasicStationStatusConnectionState:
    if value in BASIC_STATION_STATUS_CONNECTION_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BASIC_STATION_STATUS_CONNECTION_STATE_VALUES!r}"
    )

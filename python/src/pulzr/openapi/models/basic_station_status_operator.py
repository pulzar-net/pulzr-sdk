from typing import Literal

BasicStationStatusOperator = Literal["customer", "parkeze"]

BASIC_STATION_STATUS_OPERATOR_VALUES: set[BasicStationStatusOperator] = {
    "customer",
    "parkeze",
}


def check_basic_station_status_operator(value: str) -> BasicStationStatusOperator:
    if value in BASIC_STATION_STATUS_OPERATOR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BASIC_STATION_STATUS_OPERATOR_VALUES!r}"
    )

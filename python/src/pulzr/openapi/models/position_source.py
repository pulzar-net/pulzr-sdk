from typing import Literal

PositionSource = Literal["device", "gateway", "manual", "solved"]

POSITION_SOURCE_VALUES: set[PositionSource] = {
    "device",
    "gateway",
    "manual",
    "solved",
}


def check_position_source(value: str) -> PositionSource:
    if value in POSITION_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {POSITION_SOURCE_VALUES!r}"
    )

from typing import Literal

PositionMethod = Literal["centroid", "rssi", "tdoa"]

POSITION_METHOD_VALUES: set[PositionMethod] = {
    "centroid",
    "rssi",
    "tdoa",
}


def check_position_method(value: str) -> PositionMethod:
    if value in POSITION_METHOD_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {POSITION_METHOD_VALUES!r}"
    )

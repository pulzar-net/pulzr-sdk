from typing import Literal

SolvedPositionMethod = Literal["centroid", "rssi", "tdoa"]

SOLVED_POSITION_METHOD_VALUES: set[SolvedPositionMethod] = {
    "centroid",
    "rssi",
    "tdoa",
}


def check_solved_position_method(value: str) -> SolvedPositionMethod:
    if value in SOLVED_POSITION_METHOD_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SOLVED_POSITION_METHOD_VALUES!r}"
    )

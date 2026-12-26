from typing import Literal

IntervalBasis = Literal["default", "device", "estimated", "set", "type"]

INTERVAL_BASIS_VALUES: set[IntervalBasis] = {
    "default",
    "device",
    "estimated",
    "set",
    "type",
}


def check_interval_basis(value: str) -> IntervalBasis:
    if value in INTERVAL_BASIS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INTERVAL_BASIS_VALUES!r}"
    )

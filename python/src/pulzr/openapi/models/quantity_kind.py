from typing import Literal

QuantityKind = Literal["boolean", "number"]

QUANTITY_KIND_VALUES: set[QuantityKind] = {
    "boolean",
    "number",
}


def check_quantity_kind(value: str) -> QuantityKind:
    if value in QUANTITY_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {QUANTITY_KIND_VALUES!r}"
    )

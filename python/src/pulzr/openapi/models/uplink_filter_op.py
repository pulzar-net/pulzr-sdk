from typing import Literal

UplinkFilterOp = Literal["eq", "gt", "gte", "lt", "lte", "ne"]

UPLINK_FILTER_OP_VALUES: set[UplinkFilterOp] = {
    "eq",
    "gt",
    "gte",
    "lt",
    "lte",
    "ne",
}


def check_uplink_filter_op(value: str) -> UplinkFilterOp:
    if value in UPLINK_FILTER_OP_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPLINK_FILTER_OP_VALUES!r}"
    )

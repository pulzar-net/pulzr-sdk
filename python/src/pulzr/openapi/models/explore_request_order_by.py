from typing import Literal

ExploreRequestOrderBy = Literal["newest", "oldest"]

EXPLORE_REQUEST_ORDER_BY_VALUES: set[ExploreRequestOrderBy] = {
    "newest",
    "oldest",
}


def check_explore_request_order_by(value: str) -> ExploreRequestOrderBy:
    if value in EXPLORE_REQUEST_ORDER_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EXPLORE_REQUEST_ORDER_BY_VALUES!r}"
    )

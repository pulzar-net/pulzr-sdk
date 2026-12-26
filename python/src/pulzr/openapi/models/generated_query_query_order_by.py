from typing import Literal

GeneratedQueryQueryOrderBy = Literal["newest", "oldest"]

GENERATED_QUERY_QUERY_ORDER_BY_VALUES: set[GeneratedQueryQueryOrderBy] = {
    "newest",
    "oldest",
}


def check_generated_query_query_order_by(value: str) -> GeneratedQueryQueryOrderBy:
    if value in GENERATED_QUERY_QUERY_ORDER_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GENERATED_QUERY_QUERY_ORDER_BY_VALUES!r}"
    )

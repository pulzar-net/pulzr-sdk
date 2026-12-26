from typing import Literal

GeneratedQueryQueryLimit = Literal[100, 500, 1000, 5000]

GENERATED_QUERY_QUERY_LIMIT_VALUES: set[GeneratedQueryQueryLimit] = {
    100,
    500,
    1000,
    5000,
}


def check_generated_query_query_limit(value: int) -> GeneratedQueryQueryLimit:
    if value in GENERATED_QUERY_QUERY_LIMIT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GENERATED_QUERY_QUERY_LIMIT_VALUES!r}"
    )

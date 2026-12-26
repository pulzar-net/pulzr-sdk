from typing import Literal

GeneratedQueryQueryFrom = Literal["now-1h", "now-24h", "now-30d", "now-7d", "now-90d"]

GENERATED_QUERY_QUERY_FROM_VALUES: set[GeneratedQueryQueryFrom] = {
    "now-1h",
    "now-24h",
    "now-30d",
    "now-7d",
    "now-90d",
}


def check_generated_query_query_from(value: str) -> GeneratedQueryQueryFrom:
    if value in GENERATED_QUERY_QUERY_FROM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GENERATED_QUERY_QUERY_FROM_VALUES!r}"
    )

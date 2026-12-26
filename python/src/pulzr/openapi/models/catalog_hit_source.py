from typing import Literal

CatalogHitSource = Literal["org", "parkeze", "repository"]

CATALOG_HIT_SOURCE_VALUES: set[CatalogHitSource] = {
    "org",
    "parkeze",
    "repository",
}


def check_catalog_hit_source(value: str) -> CatalogHitSource:
    if value in CATALOG_HIT_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CATALOG_HIT_SOURCE_VALUES!r}"
    )

from typing import Literal

CatalogHitTransport = Literal["ble", "lorawan"]

CATALOG_HIT_TRANSPORT_VALUES: set[CatalogHitTransport] = {
    "ble",
    "lorawan",
}


def check_catalog_hit_transport(value: str) -> CatalogHitTransport:
    if value in CATALOG_HIT_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CATALOG_HIT_TRANSPORT_VALUES!r}"
    )

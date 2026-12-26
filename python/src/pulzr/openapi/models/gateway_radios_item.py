from typing import Literal

GatewayRadiosItem = Literal["ble", "lorawan"]

GATEWAY_RADIOS_ITEM_VALUES: set[GatewayRadiosItem] = {
    "ble",
    "lorawan",
}


def check_gateway_radios_item(value: str) -> GatewayRadiosItem:
    if value in GATEWAY_RADIOS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_RADIOS_ITEM_VALUES!r}"
    )

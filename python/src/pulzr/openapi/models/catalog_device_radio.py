from typing import Literal

CatalogDeviceRadio = Literal["lorawan", "zigbee", "zwave"]

CATALOG_DEVICE_RADIO_VALUES: set[CatalogDeviceRadio] = {
    "lorawan",
    "zigbee",
    "zwave",
}


def check_catalog_device_radio(value: str) -> CatalogDeviceRadio:
    if value in CATALOG_DEVICE_RADIO_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CATALOG_DEVICE_RADIO_VALUES!r}"
    )

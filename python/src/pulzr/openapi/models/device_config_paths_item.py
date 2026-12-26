from typing import Literal

DeviceConfigPathsItem = Literal["bleGateway", "lorawan"]

DEVICE_CONFIG_PATHS_ITEM_VALUES: set[DeviceConfigPathsItem] = {
    "bleGateway",
    "lorawan",
}


def check_device_config_paths_item(value: str) -> DeviceConfigPathsItem:
    if value in DEVICE_CONFIG_PATHS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_CONFIG_PATHS_ITEM_VALUES!r}"
    )

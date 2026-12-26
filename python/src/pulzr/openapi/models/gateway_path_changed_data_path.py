from typing import Literal

GatewayPathChangedDataPath = Literal["broker", "wireguard"]

GATEWAY_PATH_CHANGED_DATA_PATH_VALUES: set[GatewayPathChangedDataPath] = {
    "broker",
    "wireguard",
}


def check_gateway_path_changed_data_path(value: str) -> GatewayPathChangedDataPath:
    if value in GATEWAY_PATH_CHANGED_DATA_PATH_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_PATH_CHANGED_DATA_PATH_VALUES!r}"
    )

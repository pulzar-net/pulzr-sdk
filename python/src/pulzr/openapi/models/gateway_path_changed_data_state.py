from typing import Literal

GatewayPathChangedDataState = Literal["down", "up"]

GATEWAY_PATH_CHANGED_DATA_STATE_VALUES: set[GatewayPathChangedDataState] = {
    "down",
    "up",
}


def check_gateway_path_changed_data_state(value: str) -> GatewayPathChangedDataState:
    if value in GATEWAY_PATH_CHANGED_DATA_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_PATH_CHANGED_DATA_STATE_VALUES!r}"
    )

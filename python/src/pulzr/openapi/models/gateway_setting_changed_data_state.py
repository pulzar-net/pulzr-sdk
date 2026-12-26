from typing import Literal

GatewaySettingChangedDataState = Literal[
    "applied", "conflict", "expired", "failed", "rolled_back"
]

GATEWAY_SETTING_CHANGED_DATA_STATE_VALUES: set[GatewaySettingChangedDataState] = {
    "applied",
    "conflict",
    "expired",
    "failed",
    "rolled_back",
}


def check_gateway_setting_changed_data_state(
    value: str,
) -> GatewaySettingChangedDataState:
    if value in GATEWAY_SETTING_CHANGED_DATA_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_SETTING_CHANGED_DATA_STATE_VALUES!r}"
    )

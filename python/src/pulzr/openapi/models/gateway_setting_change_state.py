from typing import Literal

GatewaySettingChangeState = Literal[
    "applied",
    "applying",
    "cancelled",
    "confirming",
    "conflict",
    "expired",
    "failed",
    "queued",
    "rolled_back",
    "superseded",
]

GATEWAY_SETTING_CHANGE_STATE_VALUES: set[GatewaySettingChangeState] = {
    "applied",
    "applying",
    "cancelled",
    "confirming",
    "conflict",
    "expired",
    "failed",
    "queued",
    "rolled_back",
    "superseded",
}


def check_gateway_setting_change_state(value: str) -> GatewaySettingChangeState:
    if value in GATEWAY_SETTING_CHANGE_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_SETTING_CHANGE_STATE_VALUES!r}"
    )

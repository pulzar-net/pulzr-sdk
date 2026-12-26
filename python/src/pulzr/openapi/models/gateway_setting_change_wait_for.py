from typing import Literal

GatewaySettingChangeWaitFor = Literal["free-path", "now", "reconnect"]

GATEWAY_SETTING_CHANGE_WAIT_FOR_VALUES: set[GatewaySettingChangeWaitFor] = {
    "free-path",
    "now",
    "reconnect",
}


def check_gateway_setting_change_wait_for(value: str) -> GatewaySettingChangeWaitFor:
    if value in GATEWAY_SETTING_CHANGE_WAIT_FOR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_SETTING_CHANGE_WAIT_FOR_VALUES!r}"
    )

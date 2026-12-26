from typing import Literal

ChangeGatewaySettingsRequestWaitFor = Literal["free-path", "now", "reconnect"]

CHANGE_GATEWAY_SETTINGS_REQUEST_WAIT_FOR_VALUES: set[
    ChangeGatewaySettingsRequestWaitFor
] = {
    "free-path",
    "now",
    "reconnect",
}


def check_change_gateway_settings_request_wait_for(
    value: str,
) -> ChangeGatewaySettingsRequestWaitFor:
    if value in CHANGE_GATEWAY_SETTINGS_REQUEST_WAIT_FOR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CHANGE_GATEWAY_SETTINGS_REQUEST_WAIT_FOR_VALUES!r}"
    )

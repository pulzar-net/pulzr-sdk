from typing import Literal

GatewayStateType0 = Literal["NEVER_SEEN", "OFFLINE", "ONLINE"]

GATEWAY_STATE_TYPE_0_VALUES: set[GatewayStateType0] = {
    "NEVER_SEEN",
    "OFFLINE",
    "ONLINE",
}


def check_gateway_state_type_0(value: str) -> GatewayStateType0:
    if value in GATEWAY_STATE_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_STATE_TYPE_0_VALUES!r}"
    )

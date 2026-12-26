from typing import Literal

VpnDeviceMadeState = Literal["active", "disabled", "expired"]

VPN_DEVICE_MADE_STATE_VALUES: set[VpnDeviceMadeState] = {
    "active",
    "disabled",
    "expired",
}


def check_vpn_device_made_state(value: str) -> VpnDeviceMadeState:
    if value in VPN_DEVICE_MADE_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VPN_DEVICE_MADE_STATE_VALUES!r}"
    )

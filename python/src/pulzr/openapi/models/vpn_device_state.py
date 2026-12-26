from typing import Literal

VpnDeviceState = Literal["active", "disabled", "expired"]

VPN_DEVICE_STATE_VALUES: set[VpnDeviceState] = {
    "active",
    "disabled",
    "expired",
}


def check_vpn_device_state(value: str) -> VpnDeviceState:
    if value in VPN_DEVICE_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VPN_DEVICE_STATE_VALUES!r}"
    )

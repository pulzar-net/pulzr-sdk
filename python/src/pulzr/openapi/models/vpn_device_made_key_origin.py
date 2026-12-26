from typing import Literal

VpnDeviceMadeKeyOrigin = Literal["browser", "device", "server"]

VPN_DEVICE_MADE_KEY_ORIGIN_VALUES: set[VpnDeviceMadeKeyOrigin] = {
    "browser",
    "device",
    "server",
}


def check_vpn_device_made_key_origin(value: str) -> VpnDeviceMadeKeyOrigin:
    if value in VPN_DEVICE_MADE_KEY_ORIGIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VPN_DEVICE_MADE_KEY_ORIGIN_VALUES!r}"
    )

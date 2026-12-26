from typing import Literal

VpnDeviceKeyOrigin = Literal["browser", "device", "server"]

VPN_DEVICE_KEY_ORIGIN_VALUES: set[VpnDeviceKeyOrigin] = {
    "browser",
    "device",
    "server",
}


def check_vpn_device_key_origin(value: str) -> VpnDeviceKeyOrigin:
    if value in VPN_DEVICE_KEY_ORIGIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VPN_DEVICE_KEY_ORIGIN_VALUES!r}"
    )

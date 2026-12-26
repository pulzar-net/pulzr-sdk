from typing import Literal

RotateVpnDeviceRequestKeyOrigin = Literal["browser", "device"]

ROTATE_VPN_DEVICE_REQUEST_KEY_ORIGIN_VALUES: set[RotateVpnDeviceRequestKeyOrigin] = {
    "browser",
    "device",
}


def check_rotate_vpn_device_request_key_origin(
    value: str,
) -> RotateVpnDeviceRequestKeyOrigin:
    if value in ROTATE_VPN_DEVICE_REQUEST_KEY_ORIGIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ROTATE_VPN_DEVICE_REQUEST_KEY_ORIGIN_VALUES!r}"
    )

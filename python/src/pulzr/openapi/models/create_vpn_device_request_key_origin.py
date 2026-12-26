from typing import Literal

CreateVpnDeviceRequestKeyOrigin = Literal["browser", "device"]

CREATE_VPN_DEVICE_REQUEST_KEY_ORIGIN_VALUES: set[CreateVpnDeviceRequestKeyOrigin] = {
    "browser",
    "device",
}


def check_create_vpn_device_request_key_origin(
    value: str,
) -> CreateVpnDeviceRequestKeyOrigin:
    if value in CREATE_VPN_DEVICE_REQUEST_KEY_ORIGIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_VPN_DEVICE_REQUEST_KEY_ORIGIN_VALUES!r}"
    )

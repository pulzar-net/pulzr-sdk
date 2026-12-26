from typing import Literal

ApplyDeviceConfigResponseVia = Literal["bleGateway", "lorawan"]

APPLY_DEVICE_CONFIG_RESPONSE_VIA_VALUES: set[ApplyDeviceConfigResponseVia] = {
    "bleGateway",
    "lorawan",
}


def check_apply_device_config_response_via(value: str) -> ApplyDeviceConfigResponseVia:
    if value in APPLY_DEVICE_CONFIG_RESPONSE_VIA_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APPLY_DEVICE_CONFIG_RESPONSE_VIA_VALUES!r}"
    )

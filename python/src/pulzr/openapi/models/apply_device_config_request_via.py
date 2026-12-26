from typing import Literal

ApplyDeviceConfigRequestVia = Literal["bleGateway", "lorawan"]

APPLY_DEVICE_CONFIG_REQUEST_VIA_VALUES: set[ApplyDeviceConfigRequestVia] = {
    "bleGateway",
    "lorawan",
}


def check_apply_device_config_request_via(value: str) -> ApplyDeviceConfigRequestVia:
    if value in APPLY_DEVICE_CONFIG_REQUEST_VIA_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APPLY_DEVICE_CONFIG_REQUEST_VIA_VALUES!r}"
    )

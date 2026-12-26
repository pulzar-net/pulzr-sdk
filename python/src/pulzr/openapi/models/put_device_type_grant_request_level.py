from typing import Literal

PutDeviceTypeGrantRequestLevel = Literal["edit", "read", "use"]

PUT_DEVICE_TYPE_GRANT_REQUEST_LEVEL_VALUES: set[PutDeviceTypeGrantRequestLevel] = {
    "edit",
    "read",
    "use",
}


def check_put_device_type_grant_request_level(
    value: str,
) -> PutDeviceTypeGrantRequestLevel:
    if value in PUT_DEVICE_TYPE_GRANT_REQUEST_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUT_DEVICE_TYPE_GRANT_REQUEST_LEVEL_VALUES!r}"
    )

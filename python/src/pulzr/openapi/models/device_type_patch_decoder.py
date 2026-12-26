from typing import Literal

DeviceTypePatchDecoder = Literal["cayenne_lpp", "javascript"]

DEVICE_TYPE_PATCH_DECODER_VALUES: set[DeviceTypePatchDecoder] = {
    "cayenne_lpp",
    "javascript",
}


def check_device_type_patch_decoder(value: str) -> DeviceTypePatchDecoder:
    if value in DEVICE_TYPE_PATCH_DECODER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_PATCH_DECODER_VALUES!r}"
    )

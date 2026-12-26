from typing import Literal

DeviceTypeCreateDecoder = Literal["cayenne_lpp", "javascript"]

DEVICE_TYPE_CREATE_DECODER_VALUES: set[DeviceTypeCreateDecoder] = {
    "cayenne_lpp",
    "javascript",
}


def check_device_type_create_decoder(value: str) -> DeviceTypeCreateDecoder:
    if value in DEVICE_TYPE_CREATE_DECODER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_CREATE_DECODER_VALUES!r}"
    )

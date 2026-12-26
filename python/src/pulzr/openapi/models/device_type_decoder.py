from typing import Literal

DeviceTypeDecoder = Literal["cayenne_lpp", "javascript"]

DEVICE_TYPE_DECODER_VALUES: set[DeviceTypeDecoder] = {
    "cayenne_lpp",
    "javascript",
}


def check_device_type_decoder(value: str) -> DeviceTypeDecoder:
    if value in DEVICE_TYPE_DECODER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_DECODER_VALUES!r}"
    )

from typing import Literal

LearnDeviceTypeFieldsResponseDecoder = Literal["cayenne_lpp", "javascript"]

LEARN_DEVICE_TYPE_FIELDS_RESPONSE_DECODER_VALUES: set[
    LearnDeviceTypeFieldsResponseDecoder
] = {
    "cayenne_lpp",
    "javascript",
}


def check_learn_device_type_fields_response_decoder(
    value: str,
) -> LearnDeviceTypeFieldsResponseDecoder:
    if value in LEARN_DEVICE_TYPE_FIELDS_RESPONSE_DECODER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LEARN_DEVICE_TYPE_FIELDS_RESPONSE_DECODER_VALUES!r}"
    )

from typing import Literal

LearnDeviceTypeFieldsResponseTransport = Literal["ble", "lorawan"]

LEARN_DEVICE_TYPE_FIELDS_RESPONSE_TRANSPORT_VALUES: set[
    LearnDeviceTypeFieldsResponseTransport
] = {
    "ble",
    "lorawan",
}


def check_learn_device_type_fields_response_transport(
    value: str,
) -> LearnDeviceTypeFieldsResponseTransport:
    if value in LEARN_DEVICE_TYPE_FIELDS_RESPONSE_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LEARN_DEVICE_TYPE_FIELDS_RESPONSE_TRANSPORT_VALUES!r}"
    )

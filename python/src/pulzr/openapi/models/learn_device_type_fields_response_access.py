from typing import Literal

LearnDeviceTypeFieldsResponseAccess = Literal["edit", "own", "read", "use"]

LEARN_DEVICE_TYPE_FIELDS_RESPONSE_ACCESS_VALUES: set[
    LearnDeviceTypeFieldsResponseAccess
] = {
    "edit",
    "own",
    "read",
    "use",
}


def check_learn_device_type_fields_response_access(
    value: str,
) -> LearnDeviceTypeFieldsResponseAccess:
    if value in LEARN_DEVICE_TYPE_FIELDS_RESPONSE_ACCESS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LEARN_DEVICE_TYPE_FIELDS_RESPONSE_ACCESS_VALUES!r}"
    )

from typing import Literal

RootModelLiteralSetEstimatedDeviceTypeDefault = Literal[
    "default", "device", "estimated", "set", "type"
]

ROOT_MODEL_LITERAL_SET_ESTIMATED_DEVICE_TYPE_DEFAULT_VALUES: set[
    RootModelLiteralSetEstimatedDeviceTypeDefault
] = {
    "default",
    "device",
    "estimated",
    "set",
    "type",
}


def check_root_model_literal_set_estimated_device_type_default(
    value: str,
) -> RootModelLiteralSetEstimatedDeviceTypeDefault:
    if value in ROOT_MODEL_LITERAL_SET_ESTIMATED_DEVICE_TYPE_DEFAULT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ROOT_MODEL_LITERAL_SET_ESTIMATED_DEVICE_TYPE_DEFAULT_VALUES!r}"
    )

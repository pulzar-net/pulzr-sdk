from typing import Literal

GetFirmwareImageChangesResponseStatusType0 = Literal[
    "ahead", "behind", "diverged", "identical"
]

GET_FIRMWARE_IMAGE_CHANGES_RESPONSE_STATUS_TYPE_0_VALUES: set[
    GetFirmwareImageChangesResponseStatusType0
] = {
    "ahead",
    "behind",
    "diverged",
    "identical",
}


def check_get_firmware_image_changes_response_status_type_0(
    value: str,
) -> GetFirmwareImageChangesResponseStatusType0:
    if value in GET_FIRMWARE_IMAGE_CHANGES_RESPONSE_STATUS_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_FIRMWARE_IMAGE_CHANGES_RESPONSE_STATUS_TYPE_0_VALUES!r}"
    )

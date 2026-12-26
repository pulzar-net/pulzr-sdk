from typing import Literal

GetDeviceProfileResponseFirmwareUpdateFragmentationVersion = Literal["none", "v1", "v2"]

GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_FRAGMENTATION_VERSION_VALUES: set[
    GetDeviceProfileResponseFirmwareUpdateFragmentationVersion
] = {
    "none",
    "v1",
    "v2",
}


def check_get_device_profile_response_firmware_update_fragmentation_version(
    value: str,
) -> GetDeviceProfileResponseFirmwareUpdateFragmentationVersion:
    if (
        value
        in GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_FRAGMENTATION_VERSION_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_FRAGMENTATION_VERSION_VALUES!r}"
    )

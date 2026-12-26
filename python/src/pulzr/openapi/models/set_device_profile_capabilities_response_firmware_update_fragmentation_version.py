from typing import Literal

SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentationVersion = Literal[
    "none", "v1", "v2"
]

SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_FRAGMENTATION_VERSION_VALUES: set[
    SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentationVersion
] = {
    "none",
    "v1",
    "v2",
}


def check_set_device_profile_capabilities_response_firmware_update_fragmentation_version(
    value: str,
) -> SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentationVersion:
    if (
        value
        in SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_FRAGMENTATION_VERSION_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_FRAGMENTATION_VERSION_VALUES!r}"
    )

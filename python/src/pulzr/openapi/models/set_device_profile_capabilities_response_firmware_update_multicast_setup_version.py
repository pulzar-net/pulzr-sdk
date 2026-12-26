from typing import Literal

SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetupVersion = Literal[
    "none", "v1", "v2"
]

SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_MULTICAST_SETUP_VERSION_VALUES: set[
    SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetupVersion
] = {
    "none",
    "v1",
    "v2",
}


def check_set_device_profile_capabilities_response_firmware_update_multicast_setup_version(
    value: str,
) -> SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetupVersion:
    if (
        value
        in SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_MULTICAST_SETUP_VERSION_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_MULTICAST_SETUP_VERSION_VALUES!r}"
    )

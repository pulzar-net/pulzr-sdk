from typing import Literal

SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSyncVersion = Literal[
    "none", "v1", "v2"
]

SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_CLOCK_SYNC_VERSION_VALUES: set[
    SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSyncVersion
] = {
    "none",
    "v1",
    "v2",
}


def check_set_device_profile_capabilities_response_firmware_update_clock_sync_version(
    value: str,
) -> SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSyncVersion:
    if (
        value
        in SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_CLOCK_SYNC_VERSION_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_FIRMWARE_UPDATE_CLOCK_SYNC_VERSION_VALUES!r}"
    )

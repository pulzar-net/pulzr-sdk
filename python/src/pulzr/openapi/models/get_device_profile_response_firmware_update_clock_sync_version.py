from typing import Literal

GetDeviceProfileResponseFirmwareUpdateClockSyncVersion = Literal["none", "v1", "v2"]

GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_CLOCK_SYNC_VERSION_VALUES: set[
    GetDeviceProfileResponseFirmwareUpdateClockSyncVersion
] = {
    "none",
    "v1",
    "v2",
}


def check_get_device_profile_response_firmware_update_clock_sync_version(
    value: str,
) -> GetDeviceProfileResponseFirmwareUpdateClockSyncVersion:
    if value in GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_CLOCK_SYNC_VERSION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_CLOCK_SYNC_VERSION_VALUES!r}"
    )

from typing import Literal

GetDeviceProfileResponseFirmwareUpdateMulticastSetupVersion = Literal[
    "none", "v1", "v2"
]

GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_MULTICAST_SETUP_VERSION_VALUES: set[
    GetDeviceProfileResponseFirmwareUpdateMulticastSetupVersion
] = {
    "none",
    "v1",
    "v2",
}


def check_get_device_profile_response_firmware_update_multicast_setup_version(
    value: str,
) -> GetDeviceProfileResponseFirmwareUpdateMulticastSetupVersion:
    if (
        value
        in GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_MULTICAST_SETUP_VERSION_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DEVICE_PROFILE_RESPONSE_FIRMWARE_UPDATE_MULTICAST_SETUP_VERSION_VALUES!r}"
    )

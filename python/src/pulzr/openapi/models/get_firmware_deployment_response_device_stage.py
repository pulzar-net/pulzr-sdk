from typing import Literal

GetFirmwareDeploymentResponseDeviceStage = Literal[
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
]

GET_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES: set[
    GetFirmwareDeploymentResponseDeviceStage
] = {
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
}


def check_get_firmware_deployment_response_device_stage(
    value: str,
) -> GetFirmwareDeploymentResponseDeviceStage:
    if value in GET_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES!r}"
    )

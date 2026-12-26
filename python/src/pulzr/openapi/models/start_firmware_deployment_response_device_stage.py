from typing import Literal

StartFirmwareDeploymentResponseDeviceStage = Literal[
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
]

START_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES: set[
    StartFirmwareDeploymentResponseDeviceStage
] = {
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
}


def check_start_firmware_deployment_response_device_stage(
    value: str,
) -> StartFirmwareDeploymentResponseDeviceStage:
    if value in START_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {START_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES!r}"
    )

from typing import Literal

CreateFirmwareDeploymentResponseDeviceStage = Literal[
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
]

CREATE_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES: set[
    CreateFirmwareDeploymentResponseDeviceStage
] = {
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
}


def check_create_firmware_deployment_response_device_stage(
    value: str,
) -> CreateFirmwareDeploymentResponseDeviceStage:
    if value in CREATE_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES!r}"
    )

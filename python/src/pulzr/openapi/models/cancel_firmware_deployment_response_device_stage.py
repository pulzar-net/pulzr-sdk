from typing import Literal

CancelFirmwareDeploymentResponseDeviceStage = Literal[
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
]

CANCEL_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES: set[
    CancelFirmwareDeploymentResponseDeviceStage
] = {
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
}


def check_cancel_firmware_deployment_response_device_stage(
    value: str,
) -> CancelFirmwareDeploymentResponseDeviceStage:
    if value in CANCEL_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CANCEL_FIRMWARE_DEPLOYMENT_RESPONSE_DEVICE_STAGE_VALUES!r}"
    )

from typing import Literal

StartFirmwareDeploymentResponseStatus = Literal[
    "canceled", "draft", "failed", "finished", "running"
]

START_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES: set[
    StartFirmwareDeploymentResponseStatus
] = {
    "canceled",
    "draft",
    "failed",
    "finished",
    "running",
}


def check_start_firmware_deployment_response_status(
    value: str,
) -> StartFirmwareDeploymentResponseStatus:
    if value in START_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {START_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES!r}"
    )

from typing import Literal

CancelFirmwareDeploymentResponseStatus = Literal[
    "canceled", "draft", "failed", "finished", "running"
]

CANCEL_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES: set[
    CancelFirmwareDeploymentResponseStatus
] = {
    "canceled",
    "draft",
    "failed",
    "finished",
    "running",
}


def check_cancel_firmware_deployment_response_status(
    value: str,
) -> CancelFirmwareDeploymentResponseStatus:
    if value in CANCEL_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CANCEL_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES!r}"
    )

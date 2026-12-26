from typing import Literal

CreateFirmwareDeploymentResponseStatus = Literal[
    "canceled", "draft", "failed", "finished", "running"
]

CREATE_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES: set[
    CreateFirmwareDeploymentResponseStatus
] = {
    "canceled",
    "draft",
    "failed",
    "finished",
    "running",
}


def check_create_firmware_deployment_response_status(
    value: str,
) -> CreateFirmwareDeploymentResponseStatus:
    if value in CREATE_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES!r}"
    )

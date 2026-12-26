from typing import Literal

GetFirmwareDeploymentResponseStatus = Literal[
    "canceled", "draft", "failed", "finished", "running"
]

GET_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES: set[
    GetFirmwareDeploymentResponseStatus
] = {
    "canceled",
    "draft",
    "failed",
    "finished",
    "running",
}


def check_get_firmware_deployment_response_status(
    value: str,
) -> GetFirmwareDeploymentResponseStatus:
    if value in GET_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_FIRMWARE_DEPLOYMENT_RESPONSE_STATUS_VALUES!r}"
    )

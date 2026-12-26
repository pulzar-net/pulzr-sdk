from typing import Literal

CreateFirmwareDeploymentRequestRequestStatus = Literal[
    "after_enqueue", "after_session_timeout", "none"
]

CREATE_FIRMWARE_DEPLOYMENT_REQUEST_REQUEST_STATUS_VALUES: set[
    CreateFirmwareDeploymentRequestRequestStatus
] = {
    "after_enqueue",
    "after_session_timeout",
    "none",
}


def check_create_firmware_deployment_request_request_status(
    value: str,
) -> CreateFirmwareDeploymentRequestRequestStatus:
    if value in CREATE_FIRMWARE_DEPLOYMENT_REQUEST_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_FIRMWARE_DEPLOYMENT_REQUEST_REQUEST_STATUS_VALUES!r}"
    )

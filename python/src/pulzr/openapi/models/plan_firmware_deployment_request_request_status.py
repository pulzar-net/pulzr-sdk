from typing import Literal

PlanFirmwareDeploymentRequestRequestStatus = Literal[
    "after_enqueue", "after_session_timeout", "none"
]

PLAN_FIRMWARE_DEPLOYMENT_REQUEST_REQUEST_STATUS_VALUES: set[
    PlanFirmwareDeploymentRequestRequestStatus
] = {
    "after_enqueue",
    "after_session_timeout",
    "none",
}


def check_plan_firmware_deployment_request_request_status(
    value: str,
) -> PlanFirmwareDeploymentRequestRequestStatus:
    if value in PLAN_FIRMWARE_DEPLOYMENT_REQUEST_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PLAN_FIRMWARE_DEPLOYMENT_REQUEST_REQUEST_STATUS_VALUES!r}"
    )

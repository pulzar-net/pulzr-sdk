from typing import Literal

PlanFirmwareDeploymentRequestSchedulingType = Literal["delay", "gps_time"]

PLAN_FIRMWARE_DEPLOYMENT_REQUEST_SCHEDULING_TYPE_VALUES: set[
    PlanFirmwareDeploymentRequestSchedulingType
] = {
    "delay",
    "gps_time",
}


def check_plan_firmware_deployment_request_scheduling_type(
    value: str,
) -> PlanFirmwareDeploymentRequestSchedulingType:
    if value in PLAN_FIRMWARE_DEPLOYMENT_REQUEST_SCHEDULING_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PLAN_FIRMWARE_DEPLOYMENT_REQUEST_SCHEDULING_TYPE_VALUES!r}"
    )

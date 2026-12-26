from typing import Literal

PlanFirmwareDeploymentRequestGroupType = Literal["B", "C"]

PLAN_FIRMWARE_DEPLOYMENT_REQUEST_GROUP_TYPE_VALUES: set[
    PlanFirmwareDeploymentRequestGroupType
] = {
    "B",
    "C",
}


def check_plan_firmware_deployment_request_group_type(
    value: str,
) -> PlanFirmwareDeploymentRequestGroupType:
    if value in PLAN_FIRMWARE_DEPLOYMENT_REQUEST_GROUP_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PLAN_FIRMWARE_DEPLOYMENT_REQUEST_GROUP_TYPE_VALUES!r}"
    )

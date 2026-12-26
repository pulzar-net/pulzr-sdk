from typing import Literal

CreateFirmwareDeploymentRequestSchedulingType = Literal["delay", "gps_time"]

CREATE_FIRMWARE_DEPLOYMENT_REQUEST_SCHEDULING_TYPE_VALUES: set[
    CreateFirmwareDeploymentRequestSchedulingType
] = {
    "delay",
    "gps_time",
}


def check_create_firmware_deployment_request_scheduling_type(
    value: str,
) -> CreateFirmwareDeploymentRequestSchedulingType:
    if value in CREATE_FIRMWARE_DEPLOYMENT_REQUEST_SCHEDULING_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_FIRMWARE_DEPLOYMENT_REQUEST_SCHEDULING_TYPE_VALUES!r}"
    )

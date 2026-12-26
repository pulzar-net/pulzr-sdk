from typing import Literal

CreateFirmwareDeploymentRequestGroupType = Literal["B", "C"]

CREATE_FIRMWARE_DEPLOYMENT_REQUEST_GROUP_TYPE_VALUES: set[
    CreateFirmwareDeploymentRequestGroupType
] = {
    "B",
    "C",
}


def check_create_firmware_deployment_request_group_type(
    value: str,
) -> CreateFirmwareDeploymentRequestGroupType:
    if value in CREATE_FIRMWARE_DEPLOYMENT_REQUEST_GROUP_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_FIRMWARE_DEPLOYMENT_REQUEST_GROUP_TYPE_VALUES!r}"
    )

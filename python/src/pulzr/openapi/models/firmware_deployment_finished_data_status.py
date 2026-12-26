from typing import Literal

FirmwareDeploymentFinishedDataStatus = Literal["failed", "finished"]

FIRMWARE_DEPLOYMENT_FINISHED_DATA_STATUS_VALUES: set[
    FirmwareDeploymentFinishedDataStatus
] = {
    "failed",
    "finished",
}


def check_firmware_deployment_finished_data_status(
    value: str,
) -> FirmwareDeploymentFinishedDataStatus:
    if value in FIRMWARE_DEPLOYMENT_FINISHED_DATA_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FIRMWARE_DEPLOYMENT_FINISHED_DATA_STATUS_VALUES!r}"
    )

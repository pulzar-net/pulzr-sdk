from typing import Literal

FirmwareDeploymentFinishedDataFailureStage = Literal[
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
]

FIRMWARE_DEPLOYMENT_FINISHED_DATA_FAILURE_STAGE_VALUES: set[
    FirmwareDeploymentFinishedDataFailureStage
] = {
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
}


def check_firmware_deployment_finished_data_failure_stage(
    value: str,
) -> FirmwareDeploymentFinishedDataFailureStage:
    if value in FIRMWARE_DEPLOYMENT_FINISHED_DATA_FAILURE_STAGE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FIRMWARE_DEPLOYMENT_FINISHED_DATA_FAILURE_STAGE_VALUES!r}"
    )

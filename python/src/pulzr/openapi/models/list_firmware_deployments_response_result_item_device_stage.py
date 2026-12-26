from typing import Literal

ListFirmwareDeploymentsResponseResultItemDeviceStage = Literal[
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
]

LIST_FIRMWARE_DEPLOYMENTS_RESPONSE_RESULT_ITEM_DEVICE_STAGE_VALUES: set[
    ListFirmwareDeploymentsResponseResultItemDeviceStage
] = {
    "completed",
    "failed",
    "fragmentation_setup",
    "multicast_setup",
    "pending",
    "session",
    "status_check",
}


def check_list_firmware_deployments_response_result_item_device_stage(
    value: str,
) -> ListFirmwareDeploymentsResponseResultItemDeviceStage:
    if value in LIST_FIRMWARE_DEPLOYMENTS_RESPONSE_RESULT_ITEM_DEVICE_STAGE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_FIRMWARE_DEPLOYMENTS_RESPONSE_RESULT_ITEM_DEVICE_STAGE_VALUES!r}"
    )

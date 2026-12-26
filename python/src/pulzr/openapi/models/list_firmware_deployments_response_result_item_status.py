from typing import Literal

ListFirmwareDeploymentsResponseResultItemStatus = Literal[
    "canceled", "draft", "failed", "finished", "running"
]

LIST_FIRMWARE_DEPLOYMENTS_RESPONSE_RESULT_ITEM_STATUS_VALUES: set[
    ListFirmwareDeploymentsResponseResultItemStatus
] = {
    "canceled",
    "draft",
    "failed",
    "finished",
    "running",
}


def check_list_firmware_deployments_response_result_item_status(
    value: str,
) -> ListFirmwareDeploymentsResponseResultItemStatus:
    if value in LIST_FIRMWARE_DEPLOYMENTS_RESPONSE_RESULT_ITEM_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_FIRMWARE_DEPLOYMENTS_RESPONSE_RESULT_ITEM_STATUS_VALUES!r}"
    )

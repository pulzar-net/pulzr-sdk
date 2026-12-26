from typing import Literal

SetFindingStatusRequestStatus = Literal["acknowledged", "open", "resolved"]

SET_FINDING_STATUS_REQUEST_STATUS_VALUES: set[SetFindingStatusRequestStatus] = {
    "acknowledged",
    "open",
    "resolved",
}


def check_set_finding_status_request_status(
    value: str,
) -> SetFindingStatusRequestStatus:
    if value in SET_FINDING_STATUS_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_FINDING_STATUS_REQUEST_STATUS_VALUES!r}"
    )

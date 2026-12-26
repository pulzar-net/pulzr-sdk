from typing import Literal

FindingStatus = Literal["acknowledged", "open", "resolved"]

FINDING_STATUS_VALUES: set[FindingStatus] = {
    "acknowledged",
    "open",
    "resolved",
}


def check_finding_status(value: str) -> FindingStatus:
    if value in FINDING_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FINDING_STATUS_VALUES!r}"
    )

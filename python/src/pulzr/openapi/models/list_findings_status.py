from typing import Literal

ListFindingsStatus = Literal["acknowledged", "open", "resolved"]

LIST_FINDINGS_STATUS_VALUES: set[ListFindingsStatus] = {
    "acknowledged",
    "open",
    "resolved",
}


def check_list_findings_status(value: str) -> ListFindingsStatus:
    if value in LIST_FINDINGS_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_FINDINGS_STATUS_VALUES!r}"
    )

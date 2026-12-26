from typing import Literal

ListFindingsQueryStatus = Literal["acknowledged", "open", "resolved"]

LIST_FINDINGS_QUERY_STATUS_VALUES: set[ListFindingsQueryStatus] = {
    "acknowledged",
    "open",
    "resolved",
}


def check_list_findings_query_status(value: str) -> ListFindingsQueryStatus:
    if value in LIST_FINDINGS_QUERY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_FINDINGS_QUERY_STATUS_VALUES!r}"
    )

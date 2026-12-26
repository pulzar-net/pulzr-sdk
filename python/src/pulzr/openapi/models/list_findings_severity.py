from typing import Literal

ListFindingsSeverity = Literal["critical", "info", "warning"]

LIST_FINDINGS_SEVERITY_VALUES: set[ListFindingsSeverity] = {
    "critical",
    "info",
    "warning",
}


def check_list_findings_severity(value: str) -> ListFindingsSeverity:
    if value in LIST_FINDINGS_SEVERITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_FINDINGS_SEVERITY_VALUES!r}"
    )

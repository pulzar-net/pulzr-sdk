from typing import Literal

ListFindingsQuerySeverity = Literal["critical", "info", "warning"]

LIST_FINDINGS_QUERY_SEVERITY_VALUES: set[ListFindingsQuerySeverity] = {
    "critical",
    "info",
    "warning",
}


def check_list_findings_query_severity(value: str) -> ListFindingsQuerySeverity:
    if value in LIST_FINDINGS_QUERY_SEVERITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_FINDINGS_QUERY_SEVERITY_VALUES!r}"
    )

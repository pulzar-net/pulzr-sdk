from typing import Literal

FindingReportSeverity = Literal["critical", "info", "warning"]

FINDING_REPORT_SEVERITY_VALUES: set[FindingReportSeverity] = {
    "critical",
    "info",
    "warning",
}


def check_finding_report_severity(value: str) -> FindingReportSeverity:
    if value in FINDING_REPORT_SEVERITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FINDING_REPORT_SEVERITY_VALUES!r}"
    )

from typing import Literal

AgentFindingDataFindingSeverity = Literal["critical", "info", "warning"]

AGENT_FINDING_DATA_FINDING_SEVERITY_VALUES: set[AgentFindingDataFindingSeverity] = {
    "critical",
    "info",
    "warning",
}


def check_agent_finding_data_finding_severity(
    value: str,
) -> AgentFindingDataFindingSeverity:
    if value in AGENT_FINDING_DATA_FINDING_SEVERITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_FINDING_DATA_FINDING_SEVERITY_VALUES!r}"
    )

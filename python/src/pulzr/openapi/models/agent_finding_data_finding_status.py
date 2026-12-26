from typing import Literal

AgentFindingDataFindingStatus = Literal["acknowledged", "open", "resolved"]

AGENT_FINDING_DATA_FINDING_STATUS_VALUES: set[AgentFindingDataFindingStatus] = {
    "acknowledged",
    "open",
    "resolved",
}


def check_agent_finding_data_finding_status(
    value: str,
) -> AgentFindingDataFindingStatus:
    if value in AGENT_FINDING_DATA_FINDING_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_FINDING_DATA_FINDING_STATUS_VALUES!r}"
    )

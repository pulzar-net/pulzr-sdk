from typing import Literal

AgentUpdateEffort = Literal["high", "low", "max", "medium", "xhigh"]

AGENT_UPDATE_EFFORT_VALUES: set[AgentUpdateEffort] = {
    "high",
    "low",
    "max",
    "medium",
    "xhigh",
}


def check_agent_update_effort(value: str) -> AgentUpdateEffort:
    if value in AGENT_UPDATE_EFFORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_UPDATE_EFFORT_VALUES!r}"
    )

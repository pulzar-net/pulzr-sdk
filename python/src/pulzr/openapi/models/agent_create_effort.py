from typing import Literal

AgentCreateEffort = Literal["high", "low", "max", "medium", "xhigh"]

AGENT_CREATE_EFFORT_VALUES: set[AgentCreateEffort] = {
    "high",
    "low",
    "max",
    "medium",
    "xhigh",
}


def check_agent_create_effort(value: str) -> AgentCreateEffort:
    if value in AGENT_CREATE_EFFORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CREATE_EFFORT_VALUES!r}"
    )

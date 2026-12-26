from typing import Literal

AgentEffort = Literal["high", "low", "max", "medium", "xhigh"]

AGENT_EFFORT_VALUES: set[AgentEffort] = {
    "high",
    "low",
    "max",
    "medium",
    "xhigh",
}


def check_agent_effort(value: str) -> AgentEffort:
    if value in AGENT_EFFORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_EFFORT_VALUES!r}"
    )

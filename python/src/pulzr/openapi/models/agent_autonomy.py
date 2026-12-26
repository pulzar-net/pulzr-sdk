from typing import Literal

AgentAutonomy = Literal["act", "observe", "propose"]

AGENT_AUTONOMY_VALUES: set[AgentAutonomy] = {
    "act",
    "observe",
    "propose",
}


def check_agent_autonomy(value: str) -> AgentAutonomy:
    if value in AGENT_AUTONOMY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_AUTONOMY_VALUES!r}"
    )

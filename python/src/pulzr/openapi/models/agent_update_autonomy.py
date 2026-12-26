from typing import Literal

AgentUpdateAutonomy = Literal["act", "observe", "propose"]

AGENT_UPDATE_AUTONOMY_VALUES: set[AgentUpdateAutonomy] = {
    "act",
    "observe",
    "propose",
}


def check_agent_update_autonomy(value: str) -> AgentUpdateAutonomy:
    if value in AGENT_UPDATE_AUTONOMY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_UPDATE_AUTONOMY_VALUES!r}"
    )

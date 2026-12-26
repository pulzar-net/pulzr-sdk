from typing import Literal

AgentCreateAutonomy = Literal["act", "observe", "propose"]

AGENT_CREATE_AUTONOMY_VALUES: set[AgentCreateAutonomy] = {
    "act",
    "observe",
    "propose",
}


def check_agent_create_autonomy(value: str) -> AgentCreateAutonomy:
    if value in AGENT_CREATE_AUTONOMY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CREATE_AUTONOMY_VALUES!r}"
    )

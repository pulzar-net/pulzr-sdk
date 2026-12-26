from typing import Literal

AgentTemplateAutonomy = Literal["act", "observe", "propose"]

AGENT_TEMPLATE_AUTONOMY_VALUES: set[AgentTemplateAutonomy] = {
    "act",
    "observe",
    "propose",
}


def check_agent_template_autonomy(value: str) -> AgentTemplateAutonomy:
    if value in AGENT_TEMPLATE_AUTONOMY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_TEMPLATE_AUTONOMY_VALUES!r}"
    )

from typing import Literal

AssistantMessageEffort = Literal["high", "low", "max", "medium", "xhigh"]

ASSISTANT_MESSAGE_EFFORT_VALUES: set[AssistantMessageEffort] = {
    "high",
    "low",
    "max",
    "medium",
    "xhigh",
}


def check_assistant_message_effort(value: str) -> AssistantMessageEffort:
    if value in ASSISTANT_MESSAGE_EFFORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ASSISTANT_MESSAGE_EFFORT_VALUES!r}"
    )

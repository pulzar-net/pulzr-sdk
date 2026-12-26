from typing import Literal

AgentActionRequestedDataActionItemClass = Literal["destructive", "write"]

AGENT_ACTION_REQUESTED_DATA_ACTION_ITEM_CLASS_VALUES: set[
    AgentActionRequestedDataActionItemClass
] = {
    "destructive",
    "write",
}


def check_agent_action_requested_data_action_item_class(
    value: str,
) -> AgentActionRequestedDataActionItemClass:
    if value in AGENT_ACTION_REQUESTED_DATA_ACTION_ITEM_CLASS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_ACTION_REQUESTED_DATA_ACTION_ITEM_CLASS_VALUES!r}"
    )

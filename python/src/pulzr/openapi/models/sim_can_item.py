from typing import Literal

SimCanItem = Literal["console", "manage", "read"]

SIM_CAN_ITEM_VALUES: set[SimCanItem] = {
    "console",
    "manage",
    "read",
}


def check_sim_can_item(value: str) -> SimCanItem:
    if value in SIM_CAN_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SIM_CAN_ITEM_VALUES!r}"
    )

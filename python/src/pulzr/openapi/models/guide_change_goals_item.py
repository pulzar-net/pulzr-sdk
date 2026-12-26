from typing import Literal

GuideChangeGoalsItem = Literal["ble", "gateways", "ip", "lorawan"]

GUIDE_CHANGE_GOALS_ITEM_VALUES: set[GuideChangeGoalsItem] = {
    "ble",
    "gateways",
    "ip",
    "lorawan",
}


def check_guide_change_goals_item(value: str) -> GuideChangeGoalsItem:
    if value in GUIDE_CHANGE_GOALS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GUIDE_CHANGE_GOALS_ITEM_VALUES!r}"
    )

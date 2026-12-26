from typing import Literal

GuideGoalsItem = Literal["ble", "gateways", "ip", "lorawan"]

GUIDE_GOALS_ITEM_VALUES: set[GuideGoalsItem] = {
    "ble",
    "gateways",
    "ip",
    "lorawan",
}


def check_guide_goals_item(value: str) -> GuideGoalsItem:
    if value in GUIDE_GOALS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GUIDE_GOALS_ITEM_VALUES!r}"
    )

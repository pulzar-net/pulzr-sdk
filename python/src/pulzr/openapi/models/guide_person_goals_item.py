from typing import Literal

GuidePersonGoalsItem = Literal["ble", "gateways", "ip", "lorawan"]

GUIDE_PERSON_GOALS_ITEM_VALUES: set[GuidePersonGoalsItem] = {
    "ble",
    "gateways",
    "ip",
    "lorawan",
}


def check_guide_person_goals_item(value: str) -> GuidePersonGoalsItem:
    if value in GUIDE_PERSON_GOALS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GUIDE_PERSON_GOALS_ITEM_VALUES!r}"
    )

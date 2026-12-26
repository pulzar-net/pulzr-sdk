from typing import Literal

GuideChangeSkippedItem = Literal[
    "billing", "connect", "device", "gateway", "team", "uplink"
]

GUIDE_CHANGE_SKIPPED_ITEM_VALUES: set[GuideChangeSkippedItem] = {
    "billing",
    "connect",
    "device",
    "gateway",
    "team",
    "uplink",
}


def check_guide_change_skipped_item(value: str) -> GuideChangeSkippedItem:
    if value in GUIDE_CHANGE_SKIPPED_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GUIDE_CHANGE_SKIPPED_ITEM_VALUES!r}"
    )

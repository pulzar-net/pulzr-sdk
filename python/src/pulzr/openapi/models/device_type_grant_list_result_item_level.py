from typing import Literal

DeviceTypeGrantListResultItemLevel = Literal["edit", "read", "use"]

DEVICE_TYPE_GRANT_LIST_RESULT_ITEM_LEVEL_VALUES: set[
    DeviceTypeGrantListResultItemLevel
] = {
    "edit",
    "read",
    "use",
}


def check_device_type_grant_list_result_item_level(
    value: str,
) -> DeviceTypeGrantListResultItemLevel:
    if value in DEVICE_TYPE_GRANT_LIST_RESULT_ITEM_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_GRANT_LIST_RESULT_ITEM_LEVEL_VALUES!r}"
    )

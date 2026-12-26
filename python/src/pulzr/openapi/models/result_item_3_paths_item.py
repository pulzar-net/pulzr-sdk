from typing import Literal

ResultItem3PathsItem = Literal["bleGateway", "lorawan"]

RESULT_ITEM_3_PATHS_ITEM_VALUES: set[ResultItem3PathsItem] = {
    "bleGateway",
    "lorawan",
}


def check_result_item_3_paths_item(value: str) -> ResultItem3PathsItem:
    if value in RESULT_ITEM_3_PATHS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RESULT_ITEM_3_PATHS_ITEM_VALUES!r}"
    )

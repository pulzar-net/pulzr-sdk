from typing import Literal

ListConnectedPlatformsResponseResultItemAllowsAreaAccess = Literal["read", "write"]

LIST_CONNECTED_PLATFORMS_RESPONSE_RESULT_ITEM_ALLOWS_AREA_ACCESS_VALUES: set[
    ListConnectedPlatformsResponseResultItemAllowsAreaAccess
] = {
    "read",
    "write",
}


def check_list_connected_platforms_response_result_item_allows_area_access(
    value: str,
) -> ListConnectedPlatformsResponseResultItemAllowsAreaAccess:
    if value in LIST_CONNECTED_PLATFORMS_RESPONSE_RESULT_ITEM_ALLOWS_AREA_ACCESS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CONNECTED_PLATFORMS_RESPONSE_RESULT_ITEM_ALLOWS_AREA_ACCESS_VALUES!r}"
    )

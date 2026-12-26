from typing import Literal

ListGitHubFirmwareResponseResultItemKind = Literal["build", "release"]

LIST_GIT_HUB_FIRMWARE_RESPONSE_RESULT_ITEM_KIND_VALUES: set[
    ListGitHubFirmwareResponseResultItemKind
] = {
    "build",
    "release",
}


def check_list_git_hub_firmware_response_result_item_kind(
    value: str,
) -> ListGitHubFirmwareResponseResultItemKind:
    if value in LIST_GIT_HUB_FIRMWARE_RESPONSE_RESULT_ITEM_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_GIT_HUB_FIRMWARE_RESPONSE_RESULT_ITEM_KIND_VALUES!r}"
    )

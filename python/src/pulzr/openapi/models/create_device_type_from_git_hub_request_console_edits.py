from typing import Literal

CreateDeviceTypeFromGitHubRequestConsoleEdits = Literal["push", "refuse"]

CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_CONSOLE_EDITS_VALUES: set[
    CreateDeviceTypeFromGitHubRequestConsoleEdits
] = {
    "push",
    "refuse",
}


def check_create_device_type_from_git_hub_request_console_edits(
    value: str,
) -> CreateDeviceTypeFromGitHubRequestConsoleEdits:
    if value in CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_CONSOLE_EDITS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_CONSOLE_EDITS_VALUES!r}"
    )

from typing import Literal

ImportGitHubFirmwareRequestKind = Literal["build", "release"]

IMPORT_GIT_HUB_FIRMWARE_REQUEST_KIND_VALUES: set[ImportGitHubFirmwareRequestKind] = {
    "build",
    "release",
}


def check_import_git_hub_firmware_request_kind(
    value: str,
) -> ImportGitHubFirmwareRequestKind:
    if value in IMPORT_GIT_HUB_FIRMWARE_REQUEST_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {IMPORT_GIT_HUB_FIRMWARE_REQUEST_KIND_VALUES!r}"
    )

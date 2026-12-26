from typing import Literal

DeviceTypeTransferGithubType0 = Literal["ended", "kept"]

DEVICE_TYPE_TRANSFER_GITHUB_TYPE_0_VALUES: set[DeviceTypeTransferGithubType0] = {
    "ended",
    "kept",
}


def check_device_type_transfer_github_type_0(
    value: str,
) -> DeviceTypeTransferGithubType0:
    if value in DEVICE_TYPE_TRANSFER_GITHUB_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_TRANSFER_GITHUB_TYPE_0_VALUES!r}"
    )

from typing import Literal

DeviceTypeTransferPreviousOwnerKept = Literal["edit", "none", "read", "use"]

DEVICE_TYPE_TRANSFER_PREVIOUS_OWNER_KEPT_VALUES: set[
    DeviceTypeTransferPreviousOwnerKept
] = {
    "edit",
    "none",
    "read",
    "use",
}


def check_device_type_transfer_previous_owner_kept(
    value: str,
) -> DeviceTypeTransferPreviousOwnerKept:
    if value in DEVICE_TYPE_TRANSFER_PREVIOUS_OWNER_KEPT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_TYPE_TRANSFER_PREVIOUS_OWNER_KEPT_VALUES!r}"
    )

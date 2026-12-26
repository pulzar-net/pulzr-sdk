from typing import Literal

TransferDeviceTypeOwnerRequestKeep = Literal["edit", "none", "read", "use"]

TRANSFER_DEVICE_TYPE_OWNER_REQUEST_KEEP_VALUES: set[
    TransferDeviceTypeOwnerRequestKeep
] = {
    "edit",
    "none",
    "read",
    "use",
}


def check_transfer_device_type_owner_request_keep(
    value: str,
) -> TransferDeviceTypeOwnerRequestKeep:
    if value in TRANSFER_DEVICE_TYPE_OWNER_REQUEST_KEEP_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {TRANSFER_DEVICE_TYPE_OWNER_REQUEST_KEEP_VALUES!r}"
    )

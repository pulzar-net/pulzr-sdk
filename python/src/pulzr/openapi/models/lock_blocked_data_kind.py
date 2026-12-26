from typing import Literal

LockBlockedDataKind = Literal["ethernet", "usb"]

LOCK_BLOCKED_DATA_KIND_VALUES: set[LockBlockedDataKind] = {
    "ethernet",
    "usb",
}


def check_lock_blocked_data_kind(value: str) -> LockBlockedDataKind:
    if value in LOCK_BLOCKED_DATA_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LOCK_BLOCKED_DATA_KIND_VALUES!r}"
    )

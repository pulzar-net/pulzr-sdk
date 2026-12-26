from typing import Literal

RegistryEntryStatus = Literal["claimed", "unclaimed", "withdrawn"]

REGISTRY_ENTRY_STATUS_VALUES: set[RegistryEntryStatus] = {
    "claimed",
    "unclaimed",
    "withdrawn",
}


def check_registry_entry_status(value: str) -> RegistryEntryStatus:
    if value in REGISTRY_ENTRY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTRY_ENTRY_STATUS_VALUES!r}"
    )

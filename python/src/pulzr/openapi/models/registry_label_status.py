from typing import Literal

RegistryLabelStatus = Literal["claimed", "unclaimed", "withdrawn"]

REGISTRY_LABEL_STATUS_VALUES: set[RegistryLabelStatus] = {
    "claimed",
    "unclaimed",
    "withdrawn",
}


def check_registry_label_status(value: str) -> RegistryLabelStatus:
    if value in REGISTRY_LABEL_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTRY_LABEL_STATUS_VALUES!r}"
    )

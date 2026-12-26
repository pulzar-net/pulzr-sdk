from typing import Literal

ApprovalClass = Literal["destructive", "write"]

APPROVAL_CLASS_VALUES: set[ApprovalClass] = {
    "destructive",
    "write",
}


def check_approval_class(value: str) -> ApprovalClass:
    if value in APPROVAL_CLASS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APPROVAL_CLASS_VALUES!r}"
    )

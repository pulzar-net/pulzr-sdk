from typing import Literal

ApprovalDecisionType0 = Literal["approved", "denied"]

APPROVAL_DECISION_TYPE_0_VALUES: set[ApprovalDecisionType0] = {
    "approved",
    "denied",
}


def check_approval_decision_type_0(value: str) -> ApprovalDecisionType0:
    if value in APPROVAL_DECISION_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APPROVAL_DECISION_TYPE_0_VALUES!r}"
    )

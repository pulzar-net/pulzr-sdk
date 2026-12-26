from typing import Literal

FairUsePolicyMode = Literal["off", "warn"]

FAIR_USE_POLICY_MODE_VALUES: set[FairUsePolicyMode] = {
    "off",
    "warn",
}


def check_fair_use_policy_mode(value: str) -> FairUsePolicyMode:
    if value in FAIR_USE_POLICY_MODE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FAIR_USE_POLICY_MODE_VALUES!r}"
    )

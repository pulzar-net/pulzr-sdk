from typing import Literal

OnboardingSessionSourceType0 = Literal["catalog", "generated"]

ONBOARDING_SESSION_SOURCE_TYPE_0_VALUES: set[OnboardingSessionSourceType0] = {
    "catalog",
    "generated",
}


def check_onboarding_session_source_type_0(value: str) -> OnboardingSessionSourceType0:
    if value in ONBOARDING_SESSION_SOURCE_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ONBOARDING_SESSION_SOURCE_TYPE_0_VALUES!r}"
    )

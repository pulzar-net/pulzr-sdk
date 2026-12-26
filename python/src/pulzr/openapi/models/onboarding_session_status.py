from typing import Literal

OnboardingSessionStatus = Literal[
    "abandoned",
    "deploying",
    "failed",
    "generating",
    "identifying",
    "live",
    "ready",
    "registering",
    "verifying",
    "waiting_for_uplink",
]

ONBOARDING_SESSION_STATUS_VALUES: set[OnboardingSessionStatus] = {
    "abandoned",
    "deploying",
    "failed",
    "generating",
    "identifying",
    "live",
    "ready",
    "registering",
    "verifying",
    "waiting_for_uplink",
}


def check_onboarding_session_status(value: str) -> OnboardingSessionStatus:
    if value in ONBOARDING_SESSION_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ONBOARDING_SESSION_STATUS_VALUES!r}"
    )

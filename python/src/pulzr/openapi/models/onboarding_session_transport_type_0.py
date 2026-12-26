from typing import Literal

OnboardingSessionTransportType0 = Literal["ble", "lorawan"]

ONBOARDING_SESSION_TRANSPORT_TYPE_0_VALUES: set[OnboardingSessionTransportType0] = {
    "ble",
    "lorawan",
}


def check_onboarding_session_transport_type_0(
    value: str,
) -> OnboardingSessionTransportType0:
    if value in ONBOARDING_SESSION_TRANSPORT_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ONBOARDING_SESSION_TRANSPORT_TYPE_0_VALUES!r}"
    )

from typing import Literal

OnboardingSessionCatalogSource = Literal["org", "parkeze", "repository"]

ONBOARDING_SESSION_CATALOG_SOURCE_VALUES: set[OnboardingSessionCatalogSource] = {
    "org",
    "parkeze",
    "repository",
}


def check_onboarding_session_catalog_source(
    value: str,
) -> OnboardingSessionCatalogSource:
    if value in ONBOARDING_SESSION_CATALOG_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ONBOARDING_SESSION_CATALOG_SOURCE_VALUES!r}"
    )

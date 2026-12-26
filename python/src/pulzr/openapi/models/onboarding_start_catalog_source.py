from typing import Literal

OnboardingStartCatalogSource = Literal["org", "parkeze", "repository"]

ONBOARDING_START_CATALOG_SOURCE_VALUES: set[OnboardingStartCatalogSource] = {
    "org",
    "parkeze",
    "repository",
}


def check_onboarding_start_catalog_source(value: str) -> OnboardingStartCatalogSource:
    if value in ONBOARDING_START_CATALOG_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ONBOARDING_START_CATALOG_SOURCE_VALUES!r}"
    )

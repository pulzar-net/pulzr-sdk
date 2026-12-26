from typing import Literal

RegisterOnboardingDevicesRequestFormDataDryRun = Literal["1", "true"]

REGISTER_ONBOARDING_DEVICES_REQUEST_FORM_DATA_DRY_RUN_VALUES: set[
    RegisterOnboardingDevicesRequestFormDataDryRun
] = {
    "1",
    "true",
}


def check_register_onboarding_devices_request_form_data_dry_run(
    value: str,
) -> RegisterOnboardingDevicesRequestFormDataDryRun:
    if value in REGISTER_ONBOARDING_DEVICES_REQUEST_FORM_DATA_DRY_RUN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTER_ONBOARDING_DEVICES_REQUEST_FORM_DATA_DRY_RUN_VALUES!r}"
    )

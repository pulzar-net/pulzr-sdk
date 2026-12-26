from typing import Literal

DeviceFairUseDataPolicyMode = Literal["off", "warn"]

DEVICE_FAIR_USE_DATA_POLICY_MODE_VALUES: set[DeviceFairUseDataPolicyMode] = {
    "off",
    "warn",
}


def check_device_fair_use_data_policy_mode(value: str) -> DeviceFairUseDataPolicyMode:
    if value in DEVICE_FAIR_USE_DATA_POLICY_MODE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_FAIR_USE_DATA_POLICY_MODE_VALUES!r}"
    )

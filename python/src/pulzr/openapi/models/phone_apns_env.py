from typing import Literal

PhoneApnsEnv = Literal["production", "sandbox"]

PHONE_APNS_ENV_VALUES: set[PhoneApnsEnv] = {
    "production",
    "sandbox",
}


def check_phone_apns_env(value: str) -> PhoneApnsEnv:
    if value in PHONE_APNS_ENV_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PHONE_APNS_ENV_VALUES!r}"
    )

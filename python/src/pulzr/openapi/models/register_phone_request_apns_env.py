from typing import Literal

RegisterPhoneRequestApnsEnv = Literal["production", "sandbox"]

REGISTER_PHONE_REQUEST_APNS_ENV_VALUES: set[RegisterPhoneRequestApnsEnv] = {
    "production",
    "sandbox",
}


def check_register_phone_request_apns_env(value: str) -> RegisterPhoneRequestApnsEnv:
    if value in REGISTER_PHONE_REQUEST_APNS_ENV_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REGISTER_PHONE_REQUEST_APNS_ENV_VALUES!r}"
    )

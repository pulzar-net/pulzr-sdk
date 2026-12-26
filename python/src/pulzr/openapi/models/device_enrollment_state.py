from typing import Literal

DeviceEnrollmentState = Literal["expired", "live", "used"]

DEVICE_ENROLLMENT_STATE_VALUES: set[DeviceEnrollmentState] = {
    "expired",
    "live",
    "used",
}


def check_device_enrollment_state(value: str) -> DeviceEnrollmentState:
    if value in DEVICE_ENROLLMENT_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_ENROLLMENT_STATE_VALUES!r}"
    )

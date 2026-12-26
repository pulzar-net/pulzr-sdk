from typing import Literal

GattStepResult = Literal["expired", "failed", "ok", "queued", "refused", "sent"]

GATT_STEP_RESULT_VALUES: set[GattStepResult] = {
    "expired",
    "failed",
    "ok",
    "queued",
    "refused",
    "sent",
}


def check_gatt_step_result(value: str) -> GattStepResult:
    if value in GATT_STEP_RESULT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATT_STEP_RESULT_VALUES!r}"
    )

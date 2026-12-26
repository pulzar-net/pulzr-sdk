from typing import Literal

StepId = Literal["billing", "connect", "device", "gateway", "uplink"]

STEP_ID_VALUES: set[StepId] = {
    "billing",
    "connect",
    "device",
    "gateway",
    "uplink",
}


def check_step_id(value: str) -> StepId:
    if value in STEP_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STEP_ID_VALUES!r}")

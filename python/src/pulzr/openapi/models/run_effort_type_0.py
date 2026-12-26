from typing import Literal

RunEffortType0 = Literal["high", "low", "max", "medium", "xhigh"]

RUN_EFFORT_TYPE_0_VALUES: set[RunEffortType0] = {
    "high",
    "low",
    "max",
    "medium",
    "xhigh",
}


def check_run_effort_type_0(value: str) -> RunEffortType0:
    if value in RUN_EFFORT_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RUN_EFFORT_TYPE_0_VALUES!r}"
    )

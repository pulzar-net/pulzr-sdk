from typing import Literal

RunStatus = Literal[
    "awaiting_approval", "cancelled", "completed", "failed", "queued", "running"
]

RUN_STATUS_VALUES: set[RunStatus] = {
    "awaiting_approval",
    "cancelled",
    "completed",
    "failed",
    "queued",
    "running",
}


def check_run_status(value: str) -> RunStatus:
    if value in RUN_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RUN_STATUS_VALUES!r}"
    )

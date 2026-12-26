from typing import Literal

RelayStatusStatus = Literal["accepted", "done", "failed", "queued", "sent", "timeout"]

RELAY_STATUS_STATUS_VALUES: set[RelayStatusStatus] = {
    "accepted",
    "done",
    "failed",
    "queued",
    "sent",
    "timeout",
}


def check_relay_status_status(value: str) -> RelayStatusStatus:
    if value in RELAY_STATUS_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RELAY_STATUS_STATUS_VALUES!r}"
    )

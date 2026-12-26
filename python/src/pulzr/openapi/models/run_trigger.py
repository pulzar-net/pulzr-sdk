from typing import Literal

RunTrigger = Literal["event", "interactive", "manual", "schedule"]

RUN_TRIGGER_VALUES: set[RunTrigger] = {
    "event",
    "interactive",
    "manual",
    "schedule",
}


def check_run_trigger(value: str) -> RunTrigger:
    if value in RUN_TRIGGER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RUN_TRIGGER_VALUES!r}"
    )

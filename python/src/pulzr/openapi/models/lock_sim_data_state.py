from typing import Literal

LockSimDataState = Literal["absent", "mismatch", "ok", "unpinned"]

LOCK_SIM_DATA_STATE_VALUES: set[LockSimDataState] = {
    "absent",
    "mismatch",
    "ok",
    "unpinned",
}


def check_lock_sim_data_state(value: str) -> LockSimDataState:
    if value in LOCK_SIM_DATA_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LOCK_SIM_DATA_STATE_VALUES!r}"
    )

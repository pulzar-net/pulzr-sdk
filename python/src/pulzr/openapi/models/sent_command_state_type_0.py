from typing import Literal

SentCommandStateType0 = Literal["accepted", "queued", "refused", "sent"]

SENT_COMMAND_STATE_TYPE_0_VALUES: set[SentCommandStateType0] = {
    "accepted",
    "queued",
    "refused",
    "sent",
}


def check_sent_command_state_type_0(value: str) -> SentCommandStateType0:
    if value in SENT_COMMAND_STATE_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SENT_COMMAND_STATE_TYPE_0_VALUES!r}"
    )

from typing import Literal

CommandResultDataResult = Literal["expired", "failed", "ok", "refused"]

COMMAND_RESULT_DATA_RESULT_VALUES: set[CommandResultDataResult] = {
    "expired",
    "failed",
    "ok",
    "refused",
}


def check_command_result_data_result(value: str) -> CommandResultDataResult:
    if value in COMMAND_RESULT_DATA_RESULT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {COMMAND_RESULT_DATA_RESULT_VALUES!r}"
    )

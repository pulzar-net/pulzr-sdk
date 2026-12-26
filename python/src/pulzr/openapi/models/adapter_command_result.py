from typing import Literal

AdapterCommandResult = Literal["expired", "failed", "ok", "queued", "refused", "sent"]

ADAPTER_COMMAND_RESULT_VALUES: set[AdapterCommandResult] = {
    "expired",
    "failed",
    "ok",
    "queued",
    "refused",
    "sent",
}


def check_adapter_command_result(value: str) -> AdapterCommandResult:
    if value in ADAPTER_COMMAND_RESULT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADAPTER_COMMAND_RESULT_VALUES!r}"
    )

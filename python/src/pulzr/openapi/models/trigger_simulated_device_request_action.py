from typing import Literal

TriggerSimulatedDeviceRequestAction = Literal["flip", "report"]

TRIGGER_SIMULATED_DEVICE_REQUEST_ACTION_VALUES: set[
    TriggerSimulatedDeviceRequestAction
] = {
    "flip",
    "report",
}


def check_trigger_simulated_device_request_action(
    value: str,
) -> TriggerSimulatedDeviceRequestAction:
    if value in TRIGGER_SIMULATED_DEVICE_REQUEST_ACTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {TRIGGER_SIMULATED_DEVICE_REQUEST_ACTION_VALUES!r}"
    )

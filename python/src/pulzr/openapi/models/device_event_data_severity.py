from typing import Literal

DeviceEventDataSeverity = Literal["critical", "info", "warning"]

DEVICE_EVENT_DATA_SEVERITY_VALUES: set[DeviceEventDataSeverity] = {
    "critical",
    "info",
    "warning",
}


def check_device_event_data_severity(value: str) -> DeviceEventDataSeverity:
    if value in DEVICE_EVENT_DATA_SEVERITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_EVENT_DATA_SEVERITY_VALUES!r}"
    )

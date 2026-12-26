from typing import Literal

GetDeviceReadingsFrom = Literal[
    "now-1h", "now-24h", "now-30d", "now-6h", "now-7d", "now-90d"
]

GET_DEVICE_READINGS_FROM_VALUES: set[GetDeviceReadingsFrom] = {
    "now-1h",
    "now-24h",
    "now-30d",
    "now-6h",
    "now-7d",
    "now-90d",
}


def check_get_device_readings_from(value: str) -> GetDeviceReadingsFrom:
    if value in GET_DEVICE_READINGS_FROM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DEVICE_READINGS_FROM_VALUES!r}"
    )

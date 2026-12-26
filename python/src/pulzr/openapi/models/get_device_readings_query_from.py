from typing import Literal

GetDeviceReadingsQueryFrom = Literal[
    "now-1h", "now-24h", "now-30d", "now-6h", "now-7d", "now-90d"
]

GET_DEVICE_READINGS_QUERY_FROM_VALUES: set[GetDeviceReadingsQueryFrom] = {
    "now-1h",
    "now-24h",
    "now-30d",
    "now-6h",
    "now-7d",
    "now-90d",
}


def check_get_device_readings_query_from(value: str) -> GetDeviceReadingsQueryFrom:
    if value in GET_DEVICE_READINGS_QUERY_FROM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DEVICE_READINGS_QUERY_FROM_VALUES!r}"
    )

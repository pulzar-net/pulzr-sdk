from typing import Literal

ImportLibraryDeviceRequestLibrary = Literal["zigbee", "zwave"]

IMPORT_LIBRARY_DEVICE_REQUEST_LIBRARY_VALUES: set[ImportLibraryDeviceRequestLibrary] = {
    "zigbee",
    "zwave",
}


def check_import_library_device_request_library(
    value: str,
) -> ImportLibraryDeviceRequestLibrary:
    if value in IMPORT_LIBRARY_DEVICE_REQUEST_LIBRARY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {IMPORT_LIBRARY_DEVICE_REQUEST_LIBRARY_VALUES!r}"
    )

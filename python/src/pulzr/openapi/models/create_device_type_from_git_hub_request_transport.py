from typing import Literal

CreateDeviceTypeFromGitHubRequestTransport = Literal["ble", "ip", "lorawan"]

CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_TRANSPORT_VALUES: set[
    CreateDeviceTypeFromGitHubRequestTransport
] = {
    "ble",
    "ip",
    "lorawan",
}


def check_create_device_type_from_git_hub_request_transport(
    value: str,
) -> CreateDeviceTypeFromGitHubRequestTransport:
    if value in CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_TRANSPORT_VALUES!r}"
    )

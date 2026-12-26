from typing import Literal

GetDeviceProfileResponseRelayRole = Literal["end_device", "none", "relay"]

GET_DEVICE_PROFILE_RESPONSE_RELAY_ROLE_VALUES: set[
    GetDeviceProfileResponseRelayRole
] = {
    "end_device",
    "none",
    "relay",
}


def check_get_device_profile_response_relay_role(
    value: str,
) -> GetDeviceProfileResponseRelayRole:
    if value in GET_DEVICE_PROFILE_RESPONSE_RELAY_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DEVICE_PROFILE_RESPONSE_RELAY_ROLE_VALUES!r}"
    )

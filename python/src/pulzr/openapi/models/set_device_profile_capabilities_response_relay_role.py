from typing import Literal

SetDeviceProfileCapabilitiesResponseRelayRole = Literal["end_device", "none", "relay"]

SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_RELAY_ROLE_VALUES: set[
    SetDeviceProfileCapabilitiesResponseRelayRole
] = {
    "end_device",
    "none",
    "relay",
}


def check_set_device_profile_capabilities_response_relay_role(
    value: str,
) -> SetDeviceProfileCapabilitiesResponseRelayRole:
    if value in SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_RELAY_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_DEVICE_PROFILE_CAPABILITIES_RESPONSE_RELAY_ROLE_VALUES!r}"
    )

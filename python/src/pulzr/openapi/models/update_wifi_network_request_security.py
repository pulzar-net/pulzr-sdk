from typing import Literal

UpdateWifiNetworkRequestSecurity = Literal["eap", "none", "psk2", "sae", "sae-mixed"]

UPDATE_WIFI_NETWORK_REQUEST_SECURITY_VALUES: set[UpdateWifiNetworkRequestSecurity] = {
    "eap",
    "none",
    "psk2",
    "sae",
    "sae-mixed",
}


def check_update_wifi_network_request_security(
    value: str,
) -> UpdateWifiNetworkRequestSecurity:
    if value in UPDATE_WIFI_NETWORK_REQUEST_SECURITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_WIFI_NETWORK_REQUEST_SECURITY_VALUES!r}"
    )

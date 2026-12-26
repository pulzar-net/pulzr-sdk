from typing import Literal

AddWifiNetworkRequestSecurity = Literal["eap", "none", "psk2", "sae", "sae-mixed"]

ADD_WIFI_NETWORK_REQUEST_SECURITY_VALUES: set[AddWifiNetworkRequestSecurity] = {
    "eap",
    "none",
    "psk2",
    "sae",
    "sae-mixed",
}


def check_add_wifi_network_request_security(
    value: str,
) -> AddWifiNetworkRequestSecurity:
    if value in ADD_WIFI_NETWORK_REQUEST_SECURITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_WIFI_NETWORK_REQUEST_SECURITY_VALUES!r}"
    )

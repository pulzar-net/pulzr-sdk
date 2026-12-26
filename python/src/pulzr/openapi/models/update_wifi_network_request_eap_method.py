from typing import Literal

UpdateWifiNetworkRequestEapMethod = Literal["peap", "ttls"]

UPDATE_WIFI_NETWORK_REQUEST_EAP_METHOD_VALUES: set[
    UpdateWifiNetworkRequestEapMethod
] = {
    "peap",
    "ttls",
}


def check_update_wifi_network_request_eap_method(
    value: str,
) -> UpdateWifiNetworkRequestEapMethod:
    if value in UPDATE_WIFI_NETWORK_REQUEST_EAP_METHOD_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_WIFI_NETWORK_REQUEST_EAP_METHOD_VALUES!r}"
    )

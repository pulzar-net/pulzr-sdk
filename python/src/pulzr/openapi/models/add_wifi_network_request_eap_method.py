from typing import Literal

AddWifiNetworkRequestEapMethod = Literal["peap", "ttls"]

ADD_WIFI_NETWORK_REQUEST_EAP_METHOD_VALUES: set[AddWifiNetworkRequestEapMethod] = {
    "peap",
    "ttls",
}


def check_add_wifi_network_request_eap_method(
    value: str,
) -> AddWifiNetworkRequestEapMethod:
    if value in ADD_WIFI_NETWORK_REQUEST_EAP_METHOD_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_WIFI_NETWORK_REQUEST_EAP_METHOD_VALUES!r}"
    )

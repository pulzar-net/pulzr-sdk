from typing import Literal

ListWifiNetworksResponseNetworkSecurity = Literal[
    "eap", "none", "psk2", "sae", "sae-mixed"
]

LIST_WIFI_NETWORKS_RESPONSE_NETWORK_SECURITY_VALUES: set[
    ListWifiNetworksResponseNetworkSecurity
] = {
    "eap",
    "none",
    "psk2",
    "sae",
    "sae-mixed",
}


def check_list_wifi_networks_response_network_security(
    value: str,
) -> ListWifiNetworksResponseNetworkSecurity:
    if value in LIST_WIFI_NETWORKS_RESPONSE_NETWORK_SECURITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_WIFI_NETWORKS_RESPONSE_NETWORK_SECURITY_VALUES!r}"
    )

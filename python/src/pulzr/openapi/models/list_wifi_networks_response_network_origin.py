from typing import Literal

ListWifiNetworksResponseNetworkOrigin = Literal["codec", "gateway", "person"]

LIST_WIFI_NETWORKS_RESPONSE_NETWORK_ORIGIN_VALUES: set[
    ListWifiNetworksResponseNetworkOrigin
] = {
    "codec",
    "gateway",
    "person",
}


def check_list_wifi_networks_response_network_origin(
    value: str,
) -> ListWifiNetworksResponseNetworkOrigin:
    if value in LIST_WIFI_NETWORKS_RESPONSE_NETWORK_ORIGIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_WIFI_NETWORKS_RESPONSE_NETWORK_ORIGIN_VALUES!r}"
    )

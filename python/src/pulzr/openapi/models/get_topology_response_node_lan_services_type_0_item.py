from typing import Literal

GetTopologyResponseNodeLanServicesType0Item = Literal[22, 23, 80, 443, 8080, 8443]

GET_TOPOLOGY_RESPONSE_NODE_LAN_SERVICES_TYPE_0_ITEM_VALUES: set[
    GetTopologyResponseNodeLanServicesType0Item
] = {
    22,
    23,
    80,
    443,
    8080,
    8443,
}


def check_get_topology_response_node_lan_services_type_0_item(
    value: int,
) -> GetTopologyResponseNodeLanServicesType0Item:
    if value in GET_TOPOLOGY_RESPONSE_NODE_LAN_SERVICES_TYPE_0_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TOPOLOGY_RESPONSE_NODE_LAN_SERVICES_TYPE_0_ITEM_VALUES!r}"
    )

from typing import Literal

GetTopologyResponseNodeRole = Literal["device", "gateway", "lan", "relay", "unit"]

GET_TOPOLOGY_RESPONSE_NODE_ROLE_VALUES: set[GetTopologyResponseNodeRole] = {
    "device",
    "gateway",
    "lan",
    "relay",
    "unit",
}


def check_get_topology_response_node_role(value: str) -> GetTopologyResponseNodeRole:
    if value in GET_TOPOLOGY_RESPONSE_NODE_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TOPOLOGY_RESPONSE_NODE_ROLE_VALUES!r}"
    )

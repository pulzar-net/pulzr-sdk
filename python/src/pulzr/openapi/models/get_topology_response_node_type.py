from typing import Literal

GetTopologyResponseNodeType = Literal["device", "gateway"]

GET_TOPOLOGY_RESPONSE_NODE_TYPE_VALUES: set[GetTopologyResponseNodeType] = {
    "device",
    "gateway",
}


def check_get_topology_response_node_type(value: str) -> GetTopologyResponseNodeType:
    if value in GET_TOPOLOGY_RESPONSE_NODE_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TOPOLOGY_RESPONSE_NODE_TYPE_VALUES!r}"
    )

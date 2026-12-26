from typing import Literal

GetTopologyResponseNodePositionSource = Literal["gateway", "manual", "solved"]

GET_TOPOLOGY_RESPONSE_NODE_POSITION_SOURCE_VALUES: set[
    GetTopologyResponseNodePositionSource
] = {
    "gateway",
    "manual",
    "solved",
}


def check_get_topology_response_node_position_source(
    value: str,
) -> GetTopologyResponseNodePositionSource:
    if value in GET_TOPOLOGY_RESPONSE_NODE_POSITION_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TOPOLOGY_RESPONSE_NODE_POSITION_SOURCE_VALUES!r}"
    )

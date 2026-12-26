from typing import Literal

GetTopologyResponseEdgeKind = Literal[
    "backhaul", "bus", "heard", "lan", "neighbor", "relay", "route"
]

GET_TOPOLOGY_RESPONSE_EDGE_KIND_VALUES: set[GetTopologyResponseEdgeKind] = {
    "backhaul",
    "bus",
    "heard",
    "lan",
    "neighbor",
    "relay",
    "route",
}


def check_get_topology_response_edge_kind(value: str) -> GetTopologyResponseEdgeKind:
    if value in GET_TOPOLOGY_RESPONSE_EDGE_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TOPOLOGY_RESPONSE_EDGE_KIND_VALUES!r}"
    )

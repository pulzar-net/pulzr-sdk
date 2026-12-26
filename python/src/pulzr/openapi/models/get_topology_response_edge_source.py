from typing import Literal

GetTopologyResponseEdgeSource = Literal["passive", "scan"]

GET_TOPOLOGY_RESPONSE_EDGE_SOURCE_VALUES: set[GetTopologyResponseEdgeSource] = {
    "passive",
    "scan",
}


def check_get_topology_response_edge_source(
    value: str,
) -> GetTopologyResponseEdgeSource:
    if value in GET_TOPOLOGY_RESPONSE_EDGE_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TOPOLOGY_RESPONSE_EDGE_SOURCE_VALUES!r}"
    )

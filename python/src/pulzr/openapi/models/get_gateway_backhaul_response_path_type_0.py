from typing import Literal

GetGatewayBackhaulResponsePathType0 = Literal["cellular", "override", "wireguard"]

GET_GATEWAY_BACKHAUL_RESPONSE_PATH_TYPE_0_VALUES: set[
    GetGatewayBackhaulResponsePathType0
] = {
    "cellular",
    "override",
    "wireguard",
}


def check_get_gateway_backhaul_response_path_type_0(
    value: str,
) -> GetGatewayBackhaulResponsePathType0:
    if value in GET_GATEWAY_BACKHAUL_RESPONSE_PATH_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_BACKHAUL_RESPONSE_PATH_TYPE_0_VALUES!r}"
    )

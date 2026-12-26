from typing import Literal

GatewayManagementType0 = Literal["package", "parkezeos"]

GATEWAY_MANAGEMENT_TYPE_0_VALUES: set[GatewayManagementType0] = {
    "package",
    "parkezeos",
}


def check_gateway_management_type_0(value: str) -> GatewayManagementType0:
    if value in GATEWAY_MANAGEMENT_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_MANAGEMENT_TYPE_0_VALUES!r}"
    )

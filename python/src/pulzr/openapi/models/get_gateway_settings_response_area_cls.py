from typing import Literal

GetGatewaySettingsResponseAreaCls = Literal["network", "radio", "service"]

GET_GATEWAY_SETTINGS_RESPONSE_AREA_CLS_VALUES: set[
    GetGatewaySettingsResponseAreaCls
] = {
    "network",
    "radio",
    "service",
}


def check_get_gateway_settings_response_area_cls(
    value: str,
) -> GetGatewaySettingsResponseAreaCls:
    if value in GET_GATEWAY_SETTINGS_RESPONSE_AREA_CLS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_SETTINGS_RESPONSE_AREA_CLS_VALUES!r}"
    )

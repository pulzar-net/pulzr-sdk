from typing import Literal

ListGatewayAddonsResponseModemKind = Literal[
    "acm", "ethernet", "iphone", "mbim", "mode-switch", "vendor"
]

LIST_GATEWAY_ADDONS_RESPONSE_MODEM_KIND_VALUES: set[
    ListGatewayAddonsResponseModemKind
] = {
    "acm",
    "ethernet",
    "iphone",
    "mbim",
    "mode-switch",
    "vendor",
}


def check_list_gateway_addons_response_modem_kind(
    value: str,
) -> ListGatewayAddonsResponseModemKind:
    if value in LIST_GATEWAY_ADDONS_RESPONSE_MODEM_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_GATEWAY_ADDONS_RESPONSE_MODEM_KIND_VALUES!r}"
    )

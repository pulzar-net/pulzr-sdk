from typing import Literal

GatewayModemKindType0 = Literal["at", "hilink", "mbim", "qmi", "tether"]

GATEWAY_MODEM_KIND_TYPE_0_VALUES: set[GatewayModemKindType0] = {
    "at",
    "hilink",
    "mbim",
    "qmi",
    "tether",
}


def check_gateway_modem_kind_type_0(value: str) -> GatewayModemKindType0:
    if value in GATEWAY_MODEM_KIND_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_MODEM_KIND_TYPE_0_VALUES!r}"
    )

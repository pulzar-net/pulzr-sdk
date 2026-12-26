from typing import Literal

ListConfigSchemasResponseResultItemTransport = Literal["ble", "lorawan"]

LIST_CONFIG_SCHEMAS_RESPONSE_RESULT_ITEM_TRANSPORT_VALUES: set[
    ListConfigSchemasResponseResultItemTransport
] = {
    "ble",
    "lorawan",
}


def check_list_config_schemas_response_result_item_transport(
    value: str,
) -> ListConfigSchemasResponseResultItemTransport:
    if value in LIST_CONFIG_SCHEMAS_RESPONSE_RESULT_ITEM_TRANSPORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CONFIG_SCHEMAS_RESPONSE_RESULT_ITEM_TRANSPORT_VALUES!r}"
    )

from typing import Literal

ListConfigSchemasResponseResultItemPathsAdditionalPropertyItem = Literal[
    "bleGateway", "bluetooth", "lorawan"
]

LIST_CONFIG_SCHEMAS_RESPONSE_RESULT_ITEM_PATHS_ADDITIONAL_PROPERTY_ITEM_VALUES: set[
    ListConfigSchemasResponseResultItemPathsAdditionalPropertyItem
] = {
    "bleGateway",
    "bluetooth",
    "lorawan",
}


def check_list_config_schemas_response_result_item_paths_additional_property_item(
    value: str,
) -> ListConfigSchemasResponseResultItemPathsAdditionalPropertyItem:
    if (
        value
        in LIST_CONFIG_SCHEMAS_RESPONSE_RESULT_ITEM_PATHS_ADDITIONAL_PROPERTY_ITEM_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CONFIG_SCHEMAS_RESPONSE_RESULT_ITEM_PATHS_ADDITIONAL_PROPERTY_ITEM_VALUES!r}"
    )

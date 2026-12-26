from typing import Literal

GetMetricsCatalogResponseResultItemType = Literal["counter", "gauge"]

GET_METRICS_CATALOG_RESPONSE_RESULT_ITEM_TYPE_VALUES: set[
    GetMetricsCatalogResponseResultItemType
] = {
    "counter",
    "gauge",
}


def check_get_metrics_catalog_response_result_item_type(
    value: str,
) -> GetMetricsCatalogResponseResultItemType:
    if value in GET_METRICS_CATALOG_RESPONSE_RESULT_ITEM_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_METRICS_CATALOG_RESPONSE_RESULT_ITEM_TYPE_VALUES!r}"
    )

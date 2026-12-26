from typing import Literal

GetLnsDriftResponseDriftItemKind = Literal[
    "device_missing",
    "device_wrong_tenant",
    "gateway_permission",
    "org_tenant_missing",
    "org_without_tenant",
    "profile_missing",
    "tenant_without_org",
]

GET_LNS_DRIFT_RESPONSE_DRIFT_ITEM_KIND_VALUES: set[GetLnsDriftResponseDriftItemKind] = {
    "device_missing",
    "device_wrong_tenant",
    "gateway_permission",
    "org_tenant_missing",
    "org_without_tenant",
    "profile_missing",
    "tenant_without_org",
}


def check_get_lns_drift_response_drift_item_kind(
    value: str,
) -> GetLnsDriftResponseDriftItemKind:
    if value in GET_LNS_DRIFT_RESPONSE_DRIFT_ITEM_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_LNS_DRIFT_RESPONSE_DRIFT_ITEM_KIND_VALUES!r}"
    )

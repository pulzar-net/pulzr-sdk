from typing import Literal

BillingVpnDataThresholdDataThreshold = Literal[80, 100]

BILLING_VPN_DATA_THRESHOLD_DATA_THRESHOLD_VALUES: set[
    BillingVpnDataThresholdDataThreshold
] = {
    80,
    100,
}


def check_billing_vpn_data_threshold_data_threshold(
    value: int,
) -> BillingVpnDataThresholdDataThreshold:
    if value in BILLING_VPN_DATA_THRESHOLD_DATA_THRESHOLD_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BILLING_VPN_DATA_THRESHOLD_DATA_THRESHOLD_VALUES!r}"
    )

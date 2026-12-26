from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.billing_vpn_data_threshold_data_threshold import (
    BillingVpnDataThresholdDataThreshold,
    check_billing_vpn_data_threshold_data_threshold,
)

if TYPE_CHECKING:
    from ..models.billing_vpn_data_threshold_data_period import (
        BillingVpnDataThresholdDataPeriod,
    )


T = TypeVar("T", bound="BillingVpnDataThresholdData")


@_attrs_define
class BillingVpnDataThresholdData:
    """
    Attributes:
        period (BillingVpnDataThresholdDataPeriod):
        threshold (BillingVpnDataThresholdDataThreshold): Percent of the allowance reached.
        used_bytes (int): What the org's VPN devices sent and received through Pulzr's VPN this month.
        allowance_bytes (int):
        over_gb (str): Decimal GB past the allowance.
        overage_amount (str): Decimal, in currency. Computed, not charged.
        currency (str):
        charged (bool):
    """

    period: BillingVpnDataThresholdDataPeriod
    threshold: BillingVpnDataThresholdDataThreshold
    used_bytes: int
    allowance_bytes: int
    over_gb: str
    overage_amount: str
    currency: str
    charged: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period.to_dict()

        threshold: int = self.threshold

        used_bytes = self.used_bytes

        allowance_bytes = self.allowance_bytes

        over_gb = self.over_gb

        overage_amount = self.overage_amount

        currency = self.currency

        charged = self.charged

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "threshold": threshold,
                "usedBytes": used_bytes,
                "allowanceBytes": allowance_bytes,
                "overGb": over_gb,
                "overageAmount": overage_amount,
                "currency": currency,
                "charged": charged,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_vpn_data_threshold_data_period import (
            BillingVpnDataThresholdDataPeriod,  # noqa: PLC0415
        )

        d = dict(src_dict)
        period = BillingVpnDataThresholdDataPeriod.from_dict(d.pop("period"))

        threshold = check_billing_vpn_data_threshold_data_threshold(d.pop("threshold"))

        used_bytes = d.pop("usedBytes")

        allowance_bytes = d.pop("allowanceBytes")

        over_gb = d.pop("overGb")

        overage_amount = d.pop("overageAmount")

        currency = d.pop("currency")

        charged = d.pop("charged")

        billing_vpn_data_threshold_data = cls(
            period=period,
            threshold=threshold,
            used_bytes=used_bytes,
            allowance_bytes=allowance_bytes,
            over_gb=over_gb,
            overage_amount=overage_amount,
            currency=currency,
            charged=charged,
        )

        billing_vpn_data_threshold_data.additional_properties = d
        return billing_vpn_data_threshold_data

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vpn_data_allowance import VpnDataAllowance
    from ..models.vpn_data_covered_by import VpnDataCoveredBy
    from ..models.vpn_data_daily_item import VpnDataDailyItem
    from ..models.vpn_data_device import VpnDataDevice
    from ..models.vpn_data_period import VpnDataPeriod
    from ..models.vpn_data_plan import VpnDataPlan


T = TypeVar("T", bound="VpnData")


@_attrs_define
class VpnData:
    """
    Attributes:
        period (VpnDataPeriod):
        plan (None | VpnDataPlan):
        used_bytes (int): Both ways, what the allowance counts.
        rx_bytes (int): Sent by the devices.
        tx_bytes (int): Sent to the devices.
        allowance (VpnDataAllowance): Decimal strings. `includedGb` null is a plan with no VPN data allowance.
        thresholds (list[int]): Of 80 and 100, those this month has reached.
        charged (bool):
        devices (list[VpnDataDevice]):
        daily (list[VpnDataDailyItem]):
        covered_by (VpnDataCoveredBy | Unset): The reseller this org is billed through.
    """

    period: VpnDataPeriod
    plan: None | VpnDataPlan
    used_bytes: int
    rx_bytes: int
    tx_bytes: int
    allowance: VpnDataAllowance
    thresholds: list[int]
    charged: bool
    devices: list[VpnDataDevice]
    daily: list[VpnDataDailyItem]
    covered_by: VpnDataCoveredBy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vpn_data_plan import VpnDataPlan  # noqa: PLC0415

        period = self.period.to_dict()

        plan: dict[str, Any] | None
        if isinstance(self.plan, VpnDataPlan):
            plan = self.plan.to_dict()
        else:
            plan = self.plan

        used_bytes = self.used_bytes

        rx_bytes = self.rx_bytes

        tx_bytes = self.tx_bytes

        allowance = self.allowance.to_dict()

        thresholds = self.thresholds

        charged = self.charged

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        daily = []
        for daily_item_data in self.daily:
            daily_item = daily_item_data.to_dict()
            daily.append(daily_item)

        covered_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.covered_by, Unset):
            covered_by = self.covered_by.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "plan": plan,
                "usedBytes": used_bytes,
                "rxBytes": rx_bytes,
                "txBytes": tx_bytes,
                "allowance": allowance,
                "thresholds": thresholds,
                "charged": charged,
                "devices": devices,
                "daily": daily,
            }
        )
        if covered_by is not UNSET:
            field_dict["coveredBy"] = covered_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vpn_data_allowance import VpnDataAllowance  # noqa: PLC0415
        from ..models.vpn_data_covered_by import VpnDataCoveredBy  # noqa: PLC0415
        from ..models.vpn_data_daily_item import VpnDataDailyItem  # noqa: PLC0415
        from ..models.vpn_data_device import VpnDataDevice  # noqa: PLC0415
        from ..models.vpn_data_period import VpnDataPeriod  # noqa: PLC0415
        from ..models.vpn_data_plan import VpnDataPlan  # noqa: PLC0415

        d = dict(src_dict)
        period = VpnDataPeriod.from_dict(d.pop("period"))

        def _parse_plan(data: object) -> None | VpnDataPlan:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                plan_type_0 = VpnDataPlan.from_dict(data)

                return plan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | VpnDataPlan, data)

        plan = _parse_plan(d.pop("plan"))

        used_bytes = d.pop("usedBytes")

        rx_bytes = d.pop("rxBytes")

        tx_bytes = d.pop("txBytes")

        allowance = VpnDataAllowance.from_dict(d.pop("allowance"))

        thresholds = cast(list[int], d.pop("thresholds"))

        charged = d.pop("charged")

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = VpnDataDevice.from_dict(devices_item_data)

            devices.append(devices_item)

        daily = []
        _daily = d.pop("daily")
        for daily_item_data in _daily:
            daily_item = VpnDataDailyItem.from_dict(daily_item_data)

            daily.append(daily_item)

        _covered_by = d.pop("coveredBy", UNSET)
        covered_by: VpnDataCoveredBy | Unset
        if isinstance(_covered_by, Unset):
            covered_by = UNSET
        else:
            covered_by = VpnDataCoveredBy.from_dict(_covered_by)

        vpn_data = cls(
            period=period,
            plan=plan,
            used_bytes=used_bytes,
            rx_bytes=rx_bytes,
            tx_bytes=tx_bytes,
            allowance=allowance,
            thresholds=thresholds,
            charged=charged,
            devices=devices,
            daily=daily,
            covered_by=covered_by,
        )

        vpn_data.additional_properties = d
        return vpn_data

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

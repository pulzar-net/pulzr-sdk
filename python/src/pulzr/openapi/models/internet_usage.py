from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.internet_usage_client import InternetUsageClient
    from ..models.internet_usage_daily_item import InternetUsageDailyItem
    from ..models.internet_usage_gateway import InternetUsageGateway
    from ..models.internet_usage_kinds import InternetUsageKinds
    from ..models.internet_usage_period import InternetUsagePeriod


T = TypeVar("T", bound="InternetUsage")


@_attrs_define
class InternetUsage:
    """
    Attributes:
        period (InternetUsagePeriod):
        by_kind (InternetUsageKinds):
        internet_bytes (int): Every kind but the management tunnel.
        billed (bool):
        gateways (list[InternetUsageGateway]):
        clients (list[InternetUsageClient]):
        daily (list[InternetUsageDailyItem]):
    """

    period: InternetUsagePeriod
    by_kind: InternetUsageKinds
    internet_bytes: int
    billed: bool
    gateways: list[InternetUsageGateway]
    clients: list[InternetUsageClient]
    daily: list[InternetUsageDailyItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period.to_dict()

        by_kind = self.by_kind.to_dict()

        internet_bytes = self.internet_bytes

        billed = self.billed

        gateways = []
        for gateways_item_data in self.gateways:
            gateways_item = gateways_item_data.to_dict()
            gateways.append(gateways_item)

        clients = []
        for clients_item_data in self.clients:
            clients_item = clients_item_data.to_dict()
            clients.append(clients_item)

        daily = []
        for daily_item_data in self.daily:
            daily_item = daily_item_data.to_dict()
            daily.append(daily_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "byKind": by_kind,
                "internetBytes": internet_bytes,
                "billed": billed,
                "gateways": gateways,
                "clients": clients,
                "daily": daily,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.internet_usage_client import InternetUsageClient  # noqa: PLC0415
        from ..models.internet_usage_daily_item import InternetUsageDailyItem  # noqa: PLC0415
        from ..models.internet_usage_gateway import InternetUsageGateway  # noqa: PLC0415
        from ..models.internet_usage_kinds import InternetUsageKinds  # noqa: PLC0415
        from ..models.internet_usage_period import InternetUsagePeriod  # noqa: PLC0415

        d = dict(src_dict)
        period = InternetUsagePeriod.from_dict(d.pop("period"))

        by_kind = InternetUsageKinds.from_dict(d.pop("byKind"))

        internet_bytes = d.pop("internetBytes")

        billed = d.pop("billed")

        gateways = []
        _gateways = d.pop("gateways")
        for gateways_item_data in _gateways:
            gateways_item = InternetUsageGateway.from_dict(gateways_item_data)

            gateways.append(gateways_item)

        clients = []
        _clients = d.pop("clients")
        for clients_item_data in _clients:
            clients_item = InternetUsageClient.from_dict(clients_item_data)

            clients.append(clients_item)

        daily = []
        _daily = d.pop("daily")
        for daily_item_data in _daily:
            daily_item = InternetUsageDailyItem.from_dict(daily_item_data)

            daily.append(daily_item)

        internet_usage = cls(
            period=period,
            by_kind=by_kind,
            internet_bytes=internet_bytes,
            billed=billed,
            gateways=gateways,
            clients=clients,
            daily=daily,
        )

        internet_usage.additional_properties = d
        return internet_usage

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

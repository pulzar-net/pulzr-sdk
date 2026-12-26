from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.kpis_devices import KpisDevices
    from ..models.kpis_gateways import KpisGateways
    from ..models.kpis_org import KpisOrg


T = TypeVar("T", bound="Kpis")


@_attrs_define
class Kpis:
    """
    Attributes:
        scope (Literal['org']):
        org (KpisOrg):
        devices (KpisDevices):
        gateways (KpisGateways | None): Null for a caller narrowed to some applications -- a member by their roles, or a
            limited key -- whose devices and activity are counted from those applications only.
        retention_days (int | None):
    """

    scope: Literal["org"]
    org: KpisOrg
    devices: KpisDevices
    gateways: KpisGateways | None
    retention_days: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.kpis_gateways import KpisGateways  # noqa: PLC0415

        scope = self.scope

        org = self.org.to_dict()

        devices = self.devices.to_dict()

        gateways: dict[str, Any] | None
        if isinstance(self.gateways, KpisGateways):
            gateways = self.gateways.to_dict()
        else:
            gateways = self.gateways

        retention_days: int | None
        retention_days = self.retention_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "org": org,
                "devices": devices,
                "gateways": gateways,
                "retentionDays": retention_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kpis_devices import KpisDevices  # noqa: PLC0415
        from ..models.kpis_gateways import KpisGateways  # noqa: PLC0415
        from ..models.kpis_org import KpisOrg  # noqa: PLC0415

        d = dict(src_dict)
        scope = cast(Literal["org"], d.pop("scope"))
        if scope != "org":
            raise ValueError(f"scope must match const 'org', got '{scope}'")

        org = KpisOrg.from_dict(d.pop("org"))

        devices = KpisDevices.from_dict(d.pop("devices"))

        def _parse_gateways(data: object) -> KpisGateways | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gateways_type_0 = KpisGateways.from_dict(data)

                return gateways_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KpisGateways | None, data)

        gateways = _parse_gateways(d.pop("gateways"))

        def _parse_retention_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        retention_days = _parse_retention_days(d.pop("retentionDays"))

        kpis = cls(
            scope=scope,
            org=org,
            devices=devices,
            gateways=gateways,
            retention_days=retention_days,
        )

        kpis.additional_properties = d
        return kpis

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

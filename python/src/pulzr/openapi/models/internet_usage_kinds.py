from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.internet_usage_bytes import InternetUsageBytes


T = TypeVar("T", bound="InternetUsageKinds")


@_attrs_define
class InternetUsageKinds:
    """
    Attributes:
        ethernet (InternetUsageBytes):
        wifi (InternetUsageBytes):
        cellular (InternetUsageBytes):
        site (InternetUsageBytes):
        tunnel (InternetUsageBytes):
    """

    ethernet: InternetUsageBytes
    wifi: InternetUsageBytes
    cellular: InternetUsageBytes
    site: InternetUsageBytes
    tunnel: InternetUsageBytes
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ethernet = self.ethernet.to_dict()

        wifi = self.wifi.to_dict()

        cellular = self.cellular.to_dict()

        site = self.site.to_dict()

        tunnel = self.tunnel.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ethernet": ethernet,
                "wifi": wifi,
                "cellular": cellular,
                "site": site,
                "tunnel": tunnel,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.internet_usage_bytes import InternetUsageBytes  # noqa: PLC0415

        d = dict(src_dict)
        ethernet = InternetUsageBytes.from_dict(d.pop("ethernet"))

        wifi = InternetUsageBytes.from_dict(d.pop("wifi"))

        cellular = InternetUsageBytes.from_dict(d.pop("cellular"))

        site = InternetUsageBytes.from_dict(d.pop("site"))

        tunnel = InternetUsageBytes.from_dict(d.pop("tunnel"))

        internet_usage_kinds = cls(
            ethernet=ethernet,
            wifi=wifi,
            cellular=cellular,
            site=site,
            tunnel=tunnel,
        )

        internet_usage_kinds.additional_properties = d
        return internet_usage_kinds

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

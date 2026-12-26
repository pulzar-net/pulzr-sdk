from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.adopt_repository_device_request_source import (
    AdoptRepositoryDeviceRequestSource,
    check_adopt_repository_device_request_source,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AdoptRepositoryDeviceRequest")


@_attrs_define
class AdoptRepositoryDeviceRequest:
    """
    Attributes:
        vendor (str): Vendor id in the catalog.
        device (str): Device id in the catalog.
        source (AdoptRepositoryDeviceRequestSource | Unset): The catalog it comes from (GET /api/v1/device-
            repo/sources). A `zigbee` or `zwave` device is imported from its device library as from-library does, and
            answers with its pin in `library`; an existing type is updated (200). A `matter` product's type is made from its
            Matter device type's clusters, with no codec; the org's type for those vendor and product ids answers 200 when
            it has one. Default: 'ttn'.
    """

    vendor: str
    device: str
    source: AdoptRepositoryDeviceRequestSource | Unset = "ttn"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vendor = self.vendor

        device = self.device

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
                "device": device,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        vendor = d.pop("vendor")

        device = d.pop("device")

        _source = d.pop("source", UNSET)
        source: AdoptRepositoryDeviceRequestSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_adopt_repository_device_request_source(_source)

        adopt_repository_device_request = cls(
            vendor=vendor,
            device=device,
            source=source,
        )

        adopt_repository_device_request.additional_properties = d
        return adopt_repository_device_request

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

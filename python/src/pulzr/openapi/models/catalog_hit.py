from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.catalog_hit_source import CatalogHitSource, check_catalog_hit_source
from ..models.catalog_hit_transport import (
    CatalogHitTransport,
    check_catalog_hit_transport,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CatalogHit")


@_attrs_define
class CatalogHit:
    """
    Attributes:
        source (CatalogHitSource):
        id (str): A device type id, or `vendor/device` for the repository.
        vendor (str):
        model (str):
        transport (CatalogHitTransport):
        description (str):
        ready (bool): A device registered now would decode.
        device_profile_id (None | str):
        has_codec (bool | None): Null for a repository hit until it is read.
        repository (None | str | Unset): The Things Network repository device, `vendor/device`, a repository hit is or
            an org type was adopted from. A device the organization already adopted is returned as its type, not again as a
            repository hit.
    """

    source: CatalogHitSource
    id: str
    vendor: str
    model: str
    transport: CatalogHitTransport
    description: str
    ready: bool
    device_profile_id: None | str
    has_codec: bool | None
    repository: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source: str = self.source

        id = self.id

        vendor = self.vendor

        model = self.model

        transport: str = self.transport

        description = self.description

        ready = self.ready

        device_profile_id: None | str
        device_profile_id = self.device_profile_id

        has_codec: bool | None
        has_codec = self.has_codec

        repository: None | str | Unset
        if isinstance(self.repository, Unset):
            repository = UNSET
        else:
            repository = self.repository

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "id": id,
                "vendor": vendor,
                "model": model,
                "transport": transport,
                "description": description,
                "ready": ready,
                "deviceProfileId": device_profile_id,
                "hasCodec": has_codec,
            }
        )
        if repository is not UNSET:
            field_dict["repository"] = repository

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = check_catalog_hit_source(d.pop("source"))

        id = d.pop("id")

        vendor = d.pop("vendor")

        model = d.pop("model")

        transport = check_catalog_hit_transport(d.pop("transport"))

        description = d.pop("description")

        ready = d.pop("ready")

        def _parse_device_profile_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device_profile_id = _parse_device_profile_id(d.pop("deviceProfileId"))

        def _parse_has_codec(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        has_codec = _parse_has_codec(d.pop("hasCodec"))

        def _parse_repository(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repository = _parse_repository(d.pop("repository", UNSET))

        catalog_hit = cls(
            source=source,
            id=id,
            vendor=vendor,
            model=model,
            transport=transport,
            description=description,
            ready=ready,
            device_profile_id=device_profile_id,
            has_codec=has_codec,
            repository=repository,
        )

        catalog_hit.additional_properties = d
        return catalog_hit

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

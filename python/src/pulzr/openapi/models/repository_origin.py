from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_details import RepositoryDetails


T = TypeVar("T", bound="RepositoryOrigin")


@_attrs_define
class RepositoryOrigin:
    """
    Attributes:
        vendor (str): Vendor id in the repository.
        device (str): Device id in the repository.
        url (str):
        details (None | RepositoryDetails | Unset): Kept when it was adopted; null for a type adopted before types kept
            them.
    """

    vendor: str
    device: str
    url: str
    details: None | RepositoryDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.repository_details import RepositoryDetails  # noqa: PLC0415

        vendor = self.vendor

        device = self.device

        url = self.url

        details: dict[str, Any] | None | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        elif isinstance(self.details, RepositoryDetails):
            details = self.details.to_dict()
        else:
            details = self.details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
                "device": device,
                "url": url,
            }
        )
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_details import RepositoryDetails  # noqa: PLC0415

        d = dict(src_dict)
        vendor = d.pop("vendor")

        device = d.pop("device")

        url = d.pop("url")

        def _parse_details(data: object) -> None | RepositoryDetails | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                details_type_0 = RepositoryDetails.from_dict(data)

                return details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RepositoryDetails | Unset, data)

        details = _parse_details(d.pop("details", UNSET))

        repository_origin = cls(
            vendor=vendor,
            device=device,
            url=url,
            details=details,
        )

        repository_origin.additional_properties = d
        return repository_origin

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

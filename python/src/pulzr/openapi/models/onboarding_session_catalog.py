from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.onboarding_session_catalog_source import (
    OnboardingSessionCatalogSource,
    check_onboarding_session_catalog_source,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingSessionCatalog")


@_attrs_define
class OnboardingSessionCatalog:
    """
    Attributes:
        source (OnboardingSessionCatalogSource | Unset):
        id (str | Unset):
    """

    source: OnboardingSessionCatalogSource | Unset = UNSET
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _source = d.pop("source", UNSET)
        source: OnboardingSessionCatalogSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_onboarding_session_catalog_source(_source)

        id = d.pop("id", UNSET)

        onboarding_session_catalog = cls(
            source=source,
            id=id,
        )

        onboarding_session_catalog.additional_properties = d
        return onboarding_session_catalog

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adapter_discovery import AdapterDiscovery


T = TypeVar("T", bound="ListAdapterDiscoveriesResponse")


@_attrs_define
class ListAdapterDiscoveriesResponse:
    """
    Attributes:
        discoveries (list[AdapterDiscovery] | Unset):
    """

    discoveries: list[AdapterDiscovery] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        discoveries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.discoveries, Unset):
            discoveries = []
            for discoveries_item_data in self.discoveries:
                discoveries_item = discoveries_item_data.to_dict()
                discoveries.append(discoveries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if discoveries is not UNSET:
            field_dict["discoveries"] = discoveries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.adapter_discovery import AdapterDiscovery  # noqa: PLC0415

        d = dict(src_dict)
        _discoveries = d.pop("discoveries", UNSET)
        discoveries: list[AdapterDiscovery] | Unset = UNSET
        if _discoveries is not UNSET:
            discoveries = []
            for discoveries_item_data in _discoveries:
                discoveries_item = AdapterDiscovery.from_dict(discoveries_item_data)

                discoveries.append(discoveries_item)

        list_adapter_discoveries_response = cls(
            discoveries=discoveries,
        )

        list_adapter_discoveries_response.additional_properties = d
        return list_adapter_discoveries_response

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

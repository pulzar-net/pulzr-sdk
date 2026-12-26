from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_ble_devices_response_link import ListBleDevicesResponseLink
    from ..models.result_item_1 import ResultItem1


T = TypeVar("T", bound="ListBleDevicesResponse")


@_attrs_define
class ListBleDevicesResponse:
    """
    Attributes:
        result (list[ResultItem1]):
        links (list[ListBleDevicesResponseLink] | Unset): The MACs of LoRaWAN devices on both radios. Each is listed by
            the LNS, under its DevEUI, not here as a beacon.
    """

    result: list[ResultItem1]
    links: list[ListBleDevicesResponseLink] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        links: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = []
            for links_item_data in self.links:
                links_item = links_item_data.to_dict()
                links.append(links_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )
        if links is not UNSET:
            field_dict["links"] = links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_ble_devices_response_link import ListBleDevicesResponseLink  # noqa: PLC0415
        from ..models.result_item_1 import ResultItem1  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ResultItem1.from_dict(result_item_data)

            result.append(result_item)

        _links = d.pop("links", UNSET)
        links: list[ListBleDevicesResponseLink] | Unset = UNSET
        if _links is not UNSET:
            links = []
            for links_item_data in _links:
                links_item = ListBleDevicesResponseLink.from_dict(links_item_data)

                links.append(links_item)

        list_ble_devices_response = cls(
            result=result,
            links=links,
        )

        list_ble_devices_response.additional_properties = d
        return list_ble_devices_response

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

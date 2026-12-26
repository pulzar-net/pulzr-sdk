from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_lan_clients_to_add_response_result_item import (
        ListLanClientsToAddResponseResultItem,
    )


T = TypeVar("T", bound="ListLanClientsToAddResponse")


@_attrs_define
class ListLanClientsToAddResponse:
    """
    Attributes:
        result (list[ListLanClientsToAddResponseResultItem]):
    """

    result: list[ListLanClientsToAddResponseResultItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_lan_clients_to_add_response_result_item import (
            ListLanClientsToAddResponseResultItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ListLanClientsToAddResponseResultItem.from_dict(
                result_item_data
            )

            result.append(result_item)

        list_lan_clients_to_add_response = cls(
            result=result,
        )

        list_lan_clients_to_add_response.additional_properties = d
        return list_lan_clients_to_add_response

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

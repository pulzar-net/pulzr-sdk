from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_sims_response_orphaned_item import ListSimsResponseOrphanedItem
    from ..models.sim import Sim


T = TypeVar("T", bound="ListSimsResponse")


@_attrs_define
class ListSimsResponse:
    """
    Attributes:
        result (list[Sim]):
        orphaned (list[ListSimsResponseOrphanedItem] | Unset):
    """

    result: list[Sim]
    orphaned: list[ListSimsResponseOrphanedItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        orphaned: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.orphaned, Unset):
            orphaned = []
            for orphaned_item_data in self.orphaned:
                orphaned_item = orphaned_item_data.to_dict()
                orphaned.append(orphaned_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )
        if orphaned is not UNSET:
            field_dict["orphaned"] = orphaned

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_sims_response_orphaned_item import (
            ListSimsResponseOrphanedItem,  # noqa: PLC0415
        )
        from ..models.sim import Sim  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = Sim.from_dict(result_item_data)

            result.append(result_item)

        _orphaned = d.pop("orphaned", UNSET)
        orphaned: list[ListSimsResponseOrphanedItem] | Unset = UNSET
        if _orphaned is not UNSET:
            orphaned = []
            for orphaned_item_data in _orphaned:
                orphaned_item = ListSimsResponseOrphanedItem.from_dict(
                    orphaned_item_data
                )

                orphaned.append(orphaned_item)

        list_sims_response = cls(
            result=result,
            orphaned=orphaned,
        )

        list_sims_response.additional_properties = d
        return list_sims_response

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

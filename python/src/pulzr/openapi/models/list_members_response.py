from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_members_response_seats import ListMembersResponseSeats
    from ..models.member import Member


T = TypeVar("T", bound="ListMembersResponse")


@_attrs_define
class ListMembersResponse:
    """
    Attributes:
        result (list[Member]):
        seats (ListMembersResponseSeats):
        members_see_all (bool | Unset): Whether members see every application as viewers, whatever their roles.
    """

    result: list[Member]
    seats: ListMembersResponseSeats
    members_see_all: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        seats = self.seats.to_dict()

        members_see_all = self.members_see_all

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "seats": seats,
            }
        )
        if members_see_all is not UNSET:
            field_dict["membersSeeAll"] = members_see_all

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_members_response_seats import ListMembersResponseSeats  # noqa: PLC0415
        from ..models.member import Member  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = Member.from_dict(result_item_data)

            result.append(result_item)

        seats = ListMembersResponseSeats.from_dict(d.pop("seats"))

        members_see_all = d.pop("membersSeeAll", UNSET)

        list_members_response = cls(
            result=result,
            seats=seats,
            members_see_all=members_see_all,
        )

        list_members_response.additional_properties = d
        return list_members_response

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

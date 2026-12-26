from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GatewaySimSlot")


@_attrs_define
class GatewaySimSlot:
    """
    Attributes:
        slot (int | Unset):
        present (bool | Unset): Holds a SIM.
        iccid (None | str | Unset):
        active (bool | Unset): The one the modem uses.
    """

    slot: int | Unset = UNSET
    present: bool | Unset = UNSET
    iccid: None | str | Unset = UNSET
    active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot = self.slot

        present = self.present

        iccid: None | str | Unset
        if isinstance(self.iccid, Unset):
            iccid = UNSET
        else:
            iccid = self.iccid

        active = self.active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slot is not UNSET:
            field_dict["slot"] = slot
        if present is not UNSET:
            field_dict["present"] = present
        if iccid is not UNSET:
            field_dict["iccid"] = iccid
        if active is not UNSET:
            field_dict["active"] = active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        slot = d.pop("slot", UNSET)

        present = d.pop("present", UNSET)

        def _parse_iccid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        iccid = _parse_iccid(d.pop("iccid", UNSET))

        active = d.pop("active", UNSET)

        gateway_sim_slot = cls(
            slot=slot,
            present=present,
            iccid=iccid,
            active=active,
        )

        gateway_sim_slot.additional_properties = d
        return gateway_sim_slot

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

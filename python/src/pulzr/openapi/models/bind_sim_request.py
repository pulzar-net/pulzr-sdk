from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BindSimRequest")


@_attrs_define
class BindSimRequest:
    """
    Attributes:
        iccid (str):
        network_id (UUID | Unset): The org's own cellular network; omitted for Pulzr's account.
    """

    iccid: str
    network_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        iccid = self.iccid

        network_id: str | Unset = UNSET
        if not isinstance(self.network_id, Unset):
            network_id = str(self.network_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "iccid": iccid,
            }
        )
        if network_id is not UNSET:
            field_dict["networkId"] = network_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        iccid = d.pop("iccid")

        _network_id = d.pop("networkId", UNSET)
        network_id: UUID | Unset
        if isinstance(_network_id, Unset):
            network_id = UNSET
        else:
            network_id = UUID(_network_id)

        bind_sim_request = cls(
            iccid=iccid,
            network_id=network_id,
        )

        bind_sim_request.additional_properties = d
        return bind_sim_request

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

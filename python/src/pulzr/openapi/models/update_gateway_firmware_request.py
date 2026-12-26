from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateGatewayFirmwareRequest")


@_attrs_define
class UpdateGatewayFirmwareRequest:
    """
    Attributes:
        tag (str):
        over_cellular (bool | Unset):
    """

    tag: str
    over_cellular: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tag = self.tag

        over_cellular = self.over_cellular

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tag": tag,
            }
        )
        if over_cellular is not UNSET:
            field_dict["overCellular"] = over_cellular

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tag = d.pop("tag")

        over_cellular = d.pop("overCellular", UNSET)

        update_gateway_firmware_request = cls(
            tag=tag,
            over_cellular=over_cellular,
        )

        update_gateway_firmware_request.additional_properties = d
        return update_gateway_firmware_request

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

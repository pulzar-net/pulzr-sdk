from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.downlink_request_object import DownlinkRequestObject


T = TypeVar("T", bound="DownlinkRequest")


@_attrs_define
class DownlinkRequest:
    """
    Attributes:
        f_port (int):
        data (str | Unset): Base64, 1 to 242 bytes decoded. Not with `object`.
        object_ (DownlinkRequestObject | Unset): Encoded by the device profile's codec. Not with `data`.
        confirmed (bool | Unset):  Default: False.
    """

    f_port: int
    data: str | Unset = UNSET
    object_: DownlinkRequestObject | Unset = UNSET
    confirmed: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        f_port = self.f_port

        data = self.data

        object_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.object_, Unset):
            object_ = self.object_.to_dict()

        confirmed = self.confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fPort": f_port,
            }
        )
        if data is not UNSET:
            field_dict["data"] = data
        if object_ is not UNSET:
            field_dict["object"] = object_
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.downlink_request_object import DownlinkRequestObject  # noqa: PLC0415

        d = dict(src_dict)
        f_port = d.pop("fPort")

        data = d.pop("data", UNSET)

        _object_ = d.pop("object", UNSET)
        object_: DownlinkRequestObject | Unset
        if isinstance(_object_, Unset):
            object_ = UNSET
        else:
            object_ = DownlinkRequestObject.from_dict(_object_)

        confirmed = d.pop("confirmed", UNSET)

        downlink_request = cls(
            f_port=f_port,
            data=data,
            object_=object_,
            confirmed=confirmed,
        )

        downlink_request.additional_properties = d
        return downlink_request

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

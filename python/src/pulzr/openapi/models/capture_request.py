from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CaptureRequest")


@_attrs_define
class CaptureRequest:
    """
    Attributes:
        interface (str | Unset): A port or interface by its Linux name (lan1, br-lan), or any Default: 'any'.
        filter_ (str | Unset): A tcpdump (BPF) filter, e.g. host 192.168.64.20
        seconds (int | Unset):  Default: 60.
        packets (int | Unset):  Default: 10000.
    """

    interface: str | Unset = "any"
    filter_: str | Unset = UNSET
    seconds: int | Unset = 60
    packets: int | Unset = 10000
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        interface = self.interface

        filter_ = self.filter_

        seconds = self.seconds

        packets = self.packets

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if interface is not UNSET:
            field_dict["interface"] = interface
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if seconds is not UNSET:
            field_dict["seconds"] = seconds
        if packets is not UNSET:
            field_dict["packets"] = packets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        interface = d.pop("interface", UNSET)

        filter_ = d.pop("filter", UNSET)

        seconds = d.pop("seconds", UNSET)

        packets = d.pop("packets", UNSET)

        capture_request = cls(
            interface=interface,
            filter_=filter_,
            seconds=seconds,
            packets=packets,
        )

        capture_request.additional_properties = d
        return capture_request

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

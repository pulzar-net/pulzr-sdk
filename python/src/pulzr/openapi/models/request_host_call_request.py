from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RequestHostCallRequest")


@_attrs_define
class RequestHostCallRequest:
    """
    Attributes:
        name (str): The call as a codec would use it: pulzr.ecdh('x25519', ...)
        standard (str): What it implements: RFC 7748
        use_case (str): The device that needs it, and why plain JS will not do
        device (str | Unset):
        vectors (Any | Unset): Known answers from the standard
        example (str | Unset): The codec that needs it
    """

    name: str
    standard: str
    use_case: str
    device: str | Unset = UNSET
    vectors: Any | Unset = UNSET
    example: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        standard = self.standard

        use_case = self.use_case

        device = self.device

        vectors = self.vectors

        example = self.example

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "standard": standard,
                "useCase": use_case,
            }
        )
        if device is not UNSET:
            field_dict["device"] = device
        if vectors is not UNSET:
            field_dict["vectors"] = vectors
        if example is not UNSET:
            field_dict["example"] = example

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        standard = d.pop("standard")

        use_case = d.pop("useCase")

        device = d.pop("device", UNSET)

        vectors = d.pop("vectors", UNSET)

        example = d.pop("example", UNSET)

        request_host_call_request = cls(
            name=name,
            standard=standard,
            use_case=use_case,
            device=device,
            vectors=vectors,
            example=example,
        )

        request_host_call_request.additional_properties = d
        return request_host_call_request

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CodecRepairFailure")


@_attrs_define
class CodecRepairFailure:
    """A failed vector as the sandbox reported it.

    Attributes:
        name (str | Unset):
        f_port (int | Unset):
        bytes_ (str | Unset):
        expected (Any | Unset):
        output (Any | Unset):
        errors (list[str] | Unset):
        diffs (list[str] | Unset):
        crash (str | Unset):
    """

    name: str | Unset = UNSET
    f_port: int | Unset = UNSET
    bytes_: str | Unset = UNSET
    expected: Any | Unset = UNSET
    output: Any | Unset = UNSET
    errors: list[str] | Unset = UNSET
    diffs: list[str] | Unset = UNSET
    crash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        f_port = self.f_port

        bytes_ = self.bytes_

        expected = self.expected

        output = self.output

        errors: list[str] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors

        diffs: list[str] | Unset = UNSET
        if not isinstance(self.diffs, Unset):
            diffs = self.diffs

        crash = self.crash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if f_port is not UNSET:
            field_dict["fPort"] = f_port
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if expected is not UNSET:
            field_dict["expected"] = expected
        if output is not UNSET:
            field_dict["output"] = output
        if errors is not UNSET:
            field_dict["errors"] = errors
        if diffs is not UNSET:
            field_dict["diffs"] = diffs
        if crash is not UNSET:
            field_dict["crash"] = crash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        f_port = d.pop("fPort", UNSET)

        bytes_ = d.pop("bytes", UNSET)

        expected = d.pop("expected", UNSET)

        output = d.pop("output", UNSET)

        errors = cast(list[str], d.pop("errors", UNSET))

        diffs = cast(list[str], d.pop("diffs", UNSET))

        crash = d.pop("crash", UNSET)

        codec_repair_failure = cls(
            name=name,
            f_port=f_port,
            bytes_=bytes_,
            expected=expected,
            output=output,
            errors=errors,
            diffs=diffs,
            crash=crash,
        )

        codec_repair_failure.additional_properties = d
        return codec_repair_failure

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_device_example_expected_type_0 import (
        RepositoryDeviceExampleExpectedType0,
    )


T = TypeVar("T", bound="RepositoryDeviceExample")


@_attrs_define
class RepositoryDeviceExample:
    """
    Attributes:
        description (None | str | Unset):
        f_port (int | None | Unset):
        bytes_ (Any | Unset): As the repository writes it, a hex string or a list of byte values.
        expected (None | RepositoryDeviceExampleExpectedType0 | Unset):
    """

    description: None | str | Unset = UNSET
    f_port: int | None | Unset = UNSET
    bytes_: Any | Unset = UNSET
    expected: None | RepositoryDeviceExampleExpectedType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.repository_device_example_expected_type_0 import (
            RepositoryDeviceExampleExpectedType0,  # noqa: PLC0415
        )

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        f_port: int | None | Unset
        if isinstance(self.f_port, Unset):
            f_port = UNSET
        else:
            f_port = self.f_port

        bytes_ = self.bytes_

        expected: dict[str, Any] | None | Unset
        if isinstance(self.expected, Unset):
            expected = UNSET
        elif isinstance(self.expected, RepositoryDeviceExampleExpectedType0):
            expected = self.expected.to_dict()
        else:
            expected = self.expected

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if f_port is not UNSET:
            field_dict["fPort"] = f_port
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if expected is not UNSET:
            field_dict["expected"] = expected

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_device_example_expected_type_0 import (
            RepositoryDeviceExampleExpectedType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_f_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        f_port = _parse_f_port(d.pop("fPort", UNSET))

        bytes_ = d.pop("bytes", UNSET)

        def _parse_expected(
            data: object,
        ) -> None | RepositoryDeviceExampleExpectedType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expected_type_0 = RepositoryDeviceExampleExpectedType0.from_dict(data)

                return expected_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RepositoryDeviceExampleExpectedType0 | Unset, data)

        expected = _parse_expected(d.pop("expected", UNSET))

        repository_device_example = cls(
            description=description,
            f_port=f_port,
            bytes_=bytes_,
            expected=expected,
        )

        repository_device_example.additional_properties = d
        return repository_device_example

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_type import DeviceType
    from ..models.library_pin import LibraryPin


T = TypeVar("T", bound="LibraryImport")


@_attrs_define
class LibraryImport:
    """
    Attributes:
        device_type (DeviceType | Unset):
        library (LibraryPin | Unset):
    """

    device_type: DeviceType | Unset = UNSET
    library: LibraryPin | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device_type, Unset):
            device_type = self.device_type.to_dict()

        library: dict[str, Any] | Unset = UNSET
        if not isinstance(self.library, Unset):
            library = self.library.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type
        if library is not UNSET:
            field_dict["library"] = library

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_type import DeviceType  # noqa: PLC0415
        from ..models.library_pin import LibraryPin  # noqa: PLC0415

        d = dict(src_dict)
        _device_type = d.pop("deviceType", UNSET)
        device_type: DeviceType | Unset
        if isinstance(_device_type, Unset):
            device_type = UNSET
        else:
            device_type = DeviceType.from_dict(_device_type)

        _library = d.pop("library", UNSET)
        library: LibraryPin | Unset
        if isinstance(_library, Unset):
            library = UNSET
        else:
            library = LibraryPin.from_dict(_library)

        library_import = cls(
            device_type=device_type,
            library=library,
        )

        library_import.additional_properties = d
        return library_import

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

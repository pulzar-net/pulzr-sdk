from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.import_library_device_request_library import (
    ImportLibraryDeviceRequestLibrary,
    check_import_library_device_request_library,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.import_library_device_request_interview import (
        ImportLibraryDeviceRequestInterview,
    )


T = TypeVar("T", bound="ImportLibraryDeviceRequest")


@_attrs_define
class ImportLibraryDeviceRequest:
    """
    Attributes:
        library (ImportLibraryDeviceRequestLibrary):
        interview (ImportLibraryDeviceRequestInterview | Unset): For Zigbee, the gateway's state.interview.zigbee
            (pulzr-protocol).
        manufacturer (int | Unset): For Z-Wave, the manufacturer id.
        product_type (int | Unset):
        product_id (int | Unset):
        firmware (str | Unset): For Z-Wave, the device's firmware as major.minor.
        version (str | Unset): A release of the library; the latest when omitted.
    """

    library: ImportLibraryDeviceRequestLibrary
    interview: ImportLibraryDeviceRequestInterview | Unset = UNSET
    manufacturer: int | Unset = UNSET
    product_type: int | Unset = UNSET
    product_id: int | Unset = UNSET
    firmware: str | Unset = UNSET
    version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        library: str = self.library

        interview: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interview, Unset):
            interview = self.interview.to_dict()

        manufacturer = self.manufacturer

        product_type = self.product_type

        product_id = self.product_id

        firmware = self.firmware

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "library": library,
            }
        )
        if interview is not UNSET:
            field_dict["interview"] = interview
        if manufacturer is not UNSET:
            field_dict["manufacturer"] = manufacturer
        if product_type is not UNSET:
            field_dict["productType"] = product_type
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_library_device_request_interview import (
            ImportLibraryDeviceRequestInterview,  # noqa: PLC0415
        )

        d = dict(src_dict)
        library = check_import_library_device_request_library(d.pop("library"))

        _interview = d.pop("interview", UNSET)
        interview: ImportLibraryDeviceRequestInterview | Unset
        if isinstance(_interview, Unset):
            interview = UNSET
        else:
            interview = ImportLibraryDeviceRequestInterview.from_dict(_interview)

        manufacturer = d.pop("manufacturer", UNSET)

        product_type = d.pop("productType", UNSET)

        product_id = d.pop("productId", UNSET)

        firmware = d.pop("firmware", UNSET)

        version = d.pop("version", UNSET)

        import_library_device_request = cls(
            library=library,
            interview=interview,
            manufacturer=manufacturer,
            product_type=product_type,
            product_id=product_id,
            firmware=firmware,
            version=version,
        )

        import_library_device_request.additional_properties = d
        return import_library_device_request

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

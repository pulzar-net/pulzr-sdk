from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.accept_device_transfer_request_profiles import (
        AcceptDeviceTransferRequestProfiles,
    )


T = TypeVar("T", bound="AcceptDeviceTransferRequest")


@_attrs_define
class AcceptDeviceTransferRequest:
    """
    Attributes:
        confirm (str):
        application (str | Unset):
        profiles (AcceptDeviceTransferRequestProfiles | Unset):
    """

    confirm: str
    application: str | Unset = UNSET
    profiles: AcceptDeviceTransferRequestProfiles | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        confirm = self.confirm

        application = self.application

        profiles: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profiles, Unset):
            profiles = self.profiles.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "confirm": confirm,
            }
        )
        if application is not UNSET:
            field_dict["application"] = application
        if profiles is not UNSET:
            field_dict["profiles"] = profiles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.accept_device_transfer_request_profiles import (
            AcceptDeviceTransferRequestProfiles,  # noqa: PLC0415
        )

        d = dict(src_dict)
        confirm = d.pop("confirm")

        application = d.pop("application", UNSET)

        _profiles = d.pop("profiles", UNSET)
        profiles: AcceptDeviceTransferRequestProfiles | Unset
        if isinstance(_profiles, Unset):
            profiles = UNSET
        else:
            profiles = AcceptDeviceTransferRequestProfiles.from_dict(_profiles)

        accept_device_transfer_request = cls(
            confirm=confirm,
            application=application,
            profiles=profiles,
        )

        accept_device_transfer_request.additional_properties = d
        return accept_device_transfer_request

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

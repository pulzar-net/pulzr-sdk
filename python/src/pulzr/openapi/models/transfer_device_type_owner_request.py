from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transfer_device_type_owner_request_keep import (
    TransferDeviceTypeOwnerRequestKeep,
    check_transfer_device_type_owner_request_keep,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TransferDeviceTypeOwnerRequest")


@_attrs_define
class TransferDeviceTypeOwnerRequest:
    """
    Attributes:
        org (str): Alias of the new owner.
        confirm (str): The type's vendor and model, as `Vendor Model`.
        keep (TransferDeviceTypeOwnerRequestKeep | Unset): The previous owner's grant afterwards. Default: 'use'.
    """

    org: str
    confirm: str
    keep: TransferDeviceTypeOwnerRequestKeep | Unset = "use"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        org = self.org

        confirm = self.confirm

        keep: str | Unset = UNSET
        if not isinstance(self.keep, Unset):
            keep = self.keep

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "org": org,
                "confirm": confirm,
            }
        )
        if keep is not UNSET:
            field_dict["keep"] = keep

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        org = d.pop("org")

        confirm = d.pop("confirm")

        _keep = d.pop("keep", UNSET)
        keep: TransferDeviceTypeOwnerRequestKeep | Unset
        if isinstance(_keep, Unset):
            keep = UNSET
        else:
            keep = check_transfer_device_type_owner_request_keep(_keep)

        transfer_device_type_owner_request = cls(
            org=org,
            confirm=confirm,
            keep=keep,
        )

        transfer_device_type_owner_request.additional_properties = d
        return transfer_device_type_owner_request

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

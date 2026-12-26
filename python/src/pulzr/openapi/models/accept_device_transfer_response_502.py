from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_transfer import DeviceTransfer


T = TypeVar("T", bound="AcceptDeviceTransferResponse502")


@_attrs_define
class AcceptDeviceTransferResponse502:
    """
    Attributes:
        error (str | Unset):
        transfer (DeviceTransfer | Unset):
    """

    error: str | Unset = UNSET
    transfer: DeviceTransfer | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        transfer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer, Unset):
            transfer = self.transfer.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if transfer is not UNSET:
            field_dict["transfer"] = transfer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_transfer import DeviceTransfer  # noqa: PLC0415

        d = dict(src_dict)
        error = d.pop("error", UNSET)

        _transfer = d.pop("transfer", UNSET)
        transfer: DeviceTransfer | Unset
        if isinstance(_transfer, Unset):
            transfer = UNSET
        else:
            transfer = DeviceTransfer.from_dict(_transfer)

        accept_device_transfer_response_502 = cls(
            error=error,
            transfer=transfer,
        )

        accept_device_transfer_response_502.additional_properties = d
        return accept_device_transfer_response_502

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

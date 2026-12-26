from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.send_adapter_device_command_request_params import (
        SendAdapterDeviceCommandRequestParams,
    )


T = TypeVar("T", bound="SendAdapterDeviceCommandRequest")


@_attrs_define
class SendAdapterDeviceCommandRequest:
    """
    Attributes:
        name (str): settings.set, register.write, or a command its device type declares.
        params (SendAdapterDeviceCommandRequestParams | Unset): Required for settings.set and register.write.
        expiry_seconds (int | Unset):  Default: 120.
        actor (str | Unset): From a platform or an API key only. Who or what it acts for, recorded as `sentBy` "<actor>
            via <the platform or the key owner's email>".
    """

    name: str
    params: SendAdapterDeviceCommandRequestParams | Unset = UNSET
    expiry_seconds: int | Unset = 120
    actor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        expiry_seconds = self.expiry_seconds

        actor = self.actor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if params is not UNSET:
            field_dict["params"] = params
        if expiry_seconds is not UNSET:
            field_dict["expirySeconds"] = expiry_seconds
        if actor is not UNSET:
            field_dict["actor"] = actor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_adapter_device_command_request_params import (
            SendAdapterDeviceCommandRequestParams,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name")

        _params = d.pop("params", UNSET)
        params: SendAdapterDeviceCommandRequestParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = SendAdapterDeviceCommandRequestParams.from_dict(_params)

        expiry_seconds = d.pop("expirySeconds", UNSET)

        actor = d.pop("actor", UNSET)

        send_adapter_device_command_request = cls(
            name=name,
            params=params,
            expiry_seconds=expiry_seconds,
            actor=actor,
        )

        send_adapter_device_command_request.additional_properties = d
        return send_adapter_device_command_request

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

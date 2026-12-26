from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_command_role import DeviceCommandRole, check_device_command_role
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_command_bytes import DeviceCommandBytes
    from ..models.device_command_param import DeviceCommandParam


T = TypeVar("T", bound="DeviceCommand")


@_attrs_define
class DeviceCommand:
    """A command from the device type's command table. LoRaWAN commands carry `fPort` and `bytes`. `role` says who sends
    it.

        Attributes:
            id (str):
            title (str):
            params (list[DeviceCommandParam]):
            description (str | Unset):
            f_port (int | Unset):
            confirmed (bool | Unset):
            role (DeviceCommandRole | Unset): Who sends it -- an application's operators and up, or only its owners. Absent
                is owner. Org admins send anything.
            allowed (bool | Unset): In a device's command list, whether the caller may send it.
            bytes_ (list[DeviceCommandBytes | str] | Unset): The frame, in order. A hex literal, or a parameter written big-
                endian in `size` bytes.
    """

    id: str
    title: str
    params: list[DeviceCommandParam]
    description: str | Unset = UNSET
    f_port: int | Unset = UNSET
    confirmed: bool | Unset = UNSET
    role: DeviceCommandRole | Unset = UNSET
    allowed: bool | Unset = UNSET
    bytes_: list[DeviceCommandBytes | str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_command_bytes import DeviceCommandBytes  # noqa: PLC0415

        id = self.id

        title = self.title

        params = []
        for params_item_data in self.params:
            params_item = params_item_data.to_dict()
            params.append(params_item)

        description = self.description

        f_port = self.f_port

        confirmed = self.confirmed

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        allowed = self.allowed

        bytes_: list[dict[str, Any] | str] | Unset = UNSET
        if not isinstance(self.bytes_, Unset):
            bytes_ = []
            for bytes_item_data in self.bytes_:
                bytes_item: dict[str, Any] | str
                if isinstance(bytes_item_data, DeviceCommandBytes):
                    bytes_item = bytes_item_data.to_dict()
                else:
                    bytes_item = bytes_item_data
                bytes_.append(bytes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "params": params,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if f_port is not UNSET:
            field_dict["fPort"] = f_port
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed
        if role is not UNSET:
            field_dict["role"] = role
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_command_bytes import DeviceCommandBytes  # noqa: PLC0415
        from ..models.device_command_param import DeviceCommandParam  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title")

        params = []
        _params = d.pop("params")
        for params_item_data in _params:
            params_item = DeviceCommandParam.from_dict(params_item_data)

            params.append(params_item)

        description = d.pop("description", UNSET)

        f_port = d.pop("fPort", UNSET)

        confirmed = d.pop("confirmed", UNSET)

        _role = d.pop("role", UNSET)
        role: DeviceCommandRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_device_command_role(_role)

        allowed = d.pop("allowed", UNSET)

        _bytes_ = d.pop("bytes", UNSET)
        bytes_: list[DeviceCommandBytes | str] | Unset = UNSET
        if _bytes_ is not UNSET:
            bytes_ = []
            for bytes_item_data in _bytes_:

                def _parse_bytes_item(data: object) -> DeviceCommandBytes | str:
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        bytes_item_type_1 = DeviceCommandBytes.from_dict(data)

                        return bytes_item_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(DeviceCommandBytes | str, data)

                bytes_item = _parse_bytes_item(bytes_item_data)

                bytes_.append(bytes_item)

        device_command = cls(
            id=id,
            title=title,
            params=params,
            description=description,
            f_port=f_port,
            confirmed=confirmed,
            role=role,
            allowed=allowed,
            bytes_=bytes_,
        )

        device_command.additional_properties = d
        return device_command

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

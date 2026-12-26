from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.set_device_profile_capabilities_request_class_b import (
        SetDeviceProfileCapabilitiesRequestClassB,
    )
    from ..models.set_device_profile_capabilities_request_class_c import (
        SetDeviceProfileCapabilitiesRequestClassC,
    )
    from ..models.set_device_profile_capabilities_request_firmware_update import (
        SetDeviceProfileCapabilitiesRequestFirmwareUpdate,
    )
    from ..models.set_device_profile_capabilities_request_relay import (
        SetDeviceProfileCapabilitiesRequestRelay,
    )


T = TypeVar("T", bound="SetDeviceProfileCapabilitiesRequest")


@_attrs_define
class SetDeviceProfileCapabilitiesRequest:
    """
    Attributes:
        class_b (SetDeviceProfileCapabilitiesRequestClassB | Unset):
        class_c (SetDeviceProfileCapabilitiesRequestClassC | Unset):
        relay (SetDeviceProfileCapabilitiesRequestRelay | Unset):
        firmware_update (SetDeviceProfileCapabilitiesRequestFirmwareUpdate | Unset):
    """

    class_b: SetDeviceProfileCapabilitiesRequestClassB | Unset = UNSET
    class_c: SetDeviceProfileCapabilitiesRequestClassC | Unset = UNSET
    relay: SetDeviceProfileCapabilitiesRequestRelay | Unset = UNSET
    firmware_update: SetDeviceProfileCapabilitiesRequestFirmwareUpdate | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        class_b: dict[str, Any] | Unset = UNSET
        if not isinstance(self.class_b, Unset):
            class_b = self.class_b.to_dict()

        class_c: dict[str, Any] | Unset = UNSET
        if not isinstance(self.class_c, Unset):
            class_c = self.class_c.to_dict()

        relay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relay, Unset):
            relay = self.relay.to_dict()

        firmware_update: dict[str, Any] | Unset = UNSET
        if not isinstance(self.firmware_update, Unset):
            firmware_update = self.firmware_update.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if class_b is not UNSET:
            field_dict["classB"] = class_b
        if class_c is not UNSET:
            field_dict["classC"] = class_c
        if relay is not UNSET:
            field_dict["relay"] = relay
        if firmware_update is not UNSET:
            field_dict["firmwareUpdate"] = firmware_update

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_device_profile_capabilities_request_class_b import (
            SetDeviceProfileCapabilitiesRequestClassB,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_request_class_c import (
            SetDeviceProfileCapabilitiesRequestClassC,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_request_firmware_update import (
            SetDeviceProfileCapabilitiesRequestFirmwareUpdate,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_request_relay import (
            SetDeviceProfileCapabilitiesRequestRelay,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _class_b = d.pop("classB", UNSET)
        class_b: SetDeviceProfileCapabilitiesRequestClassB | Unset
        if isinstance(_class_b, Unset):
            class_b = UNSET
        else:
            class_b = SetDeviceProfileCapabilitiesRequestClassB.from_dict(_class_b)

        _class_c = d.pop("classC", UNSET)
        class_c: SetDeviceProfileCapabilitiesRequestClassC | Unset
        if isinstance(_class_c, Unset):
            class_c = UNSET
        else:
            class_c = SetDeviceProfileCapabilitiesRequestClassC.from_dict(_class_c)

        _relay = d.pop("relay", UNSET)
        relay: SetDeviceProfileCapabilitiesRequestRelay | Unset
        if isinstance(_relay, Unset):
            relay = UNSET
        else:
            relay = SetDeviceProfileCapabilitiesRequestRelay.from_dict(_relay)

        _firmware_update = d.pop("firmwareUpdate", UNSET)
        firmware_update: SetDeviceProfileCapabilitiesRequestFirmwareUpdate | Unset
        if isinstance(_firmware_update, Unset):
            firmware_update = UNSET
        else:
            firmware_update = (
                SetDeviceProfileCapabilitiesRequestFirmwareUpdate.from_dict(
                    _firmware_update
                )
            )

        set_device_profile_capabilities_request = cls(
            class_b=class_b,
            class_c=class_c,
            relay=relay,
            firmware_update=firmware_update,
        )

        set_device_profile_capabilities_request.additional_properties = d
        return set_device_profile_capabilities_request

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

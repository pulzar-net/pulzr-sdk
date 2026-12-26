from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.set_device_profile_capabilities_response_class_b import (
        SetDeviceProfileCapabilitiesResponseClassB,
    )
    from ..models.set_device_profile_capabilities_response_class_c import (
        SetDeviceProfileCapabilitiesResponseClassC,
    )
    from ..models.set_device_profile_capabilities_response_firmware_update import (
        SetDeviceProfileCapabilitiesResponseFirmwareUpdate,
    )
    from ..models.set_device_profile_capabilities_response_relay import (
        SetDeviceProfileCapabilitiesResponseRelay,
    )


T = TypeVar("T", bound="SetDeviceProfileCapabilitiesResponse")


@_attrs_define
class SetDeviceProfileCapabilitiesResponse:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        region (str | Unset):
        mac_version (str | Unset):
        uplink_interval (int | Unset):
        class_b (SetDeviceProfileCapabilitiesResponseClassB | Unset):
        class_c (SetDeviceProfileCapabilitiesResponseClassC | Unset):
        relay (SetDeviceProfileCapabilitiesResponseRelay | Unset):
        firmware_update (None | SetDeviceProfileCapabilitiesResponseFirmwareUpdate | Unset): Null when the LNS predates
            v4.12.
        can_edit (bool | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    region: str | Unset = UNSET
    mac_version: str | Unset = UNSET
    uplink_interval: int | Unset = UNSET
    class_b: SetDeviceProfileCapabilitiesResponseClassB | Unset = UNSET
    class_c: SetDeviceProfileCapabilitiesResponseClassC | Unset = UNSET
    relay: SetDeviceProfileCapabilitiesResponseRelay | Unset = UNSET
    firmware_update: (
        None | SetDeviceProfileCapabilitiesResponseFirmwareUpdate | Unset
    ) = UNSET
    can_edit: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.set_device_profile_capabilities_response_firmware_update import (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdate,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        region = self.region

        mac_version = self.mac_version

        uplink_interval = self.uplink_interval

        class_b: dict[str, Any] | Unset = UNSET
        if not isinstance(self.class_b, Unset):
            class_b = self.class_b.to_dict()

        class_c: dict[str, Any] | Unset = UNSET
        if not isinstance(self.class_c, Unset):
            class_c = self.class_c.to_dict()

        relay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relay, Unset):
            relay = self.relay.to_dict()

        firmware_update: dict[str, Any] | None | Unset
        if isinstance(self.firmware_update, Unset):
            firmware_update = UNSET
        elif isinstance(
            self.firmware_update, SetDeviceProfileCapabilitiesResponseFirmwareUpdate
        ):
            firmware_update = self.firmware_update.to_dict()
        else:
            firmware_update = self.firmware_update

        can_edit = self.can_edit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if region is not UNSET:
            field_dict["region"] = region
        if mac_version is not UNSET:
            field_dict["macVersion"] = mac_version
        if uplink_interval is not UNSET:
            field_dict["uplinkInterval"] = uplink_interval
        if class_b is not UNSET:
            field_dict["classB"] = class_b
        if class_c is not UNSET:
            field_dict["classC"] = class_c
        if relay is not UNSET:
            field_dict["relay"] = relay
        if firmware_update is not UNSET:
            field_dict["firmwareUpdate"] = firmware_update
        if can_edit is not UNSET:
            field_dict["canEdit"] = can_edit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_device_profile_capabilities_response_class_b import (
            SetDeviceProfileCapabilitiesResponseClassB,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_response_class_c import (
            SetDeviceProfileCapabilitiesResponseClassC,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_response_firmware_update import (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdate,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_response_relay import (
            SetDeviceProfileCapabilitiesResponseRelay,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        region = d.pop("region", UNSET)

        mac_version = d.pop("macVersion", UNSET)

        uplink_interval = d.pop("uplinkInterval", UNSET)

        _class_b = d.pop("classB", UNSET)
        class_b: SetDeviceProfileCapabilitiesResponseClassB | Unset
        if isinstance(_class_b, Unset):
            class_b = UNSET
        else:
            class_b = SetDeviceProfileCapabilitiesResponseClassB.from_dict(_class_b)

        _class_c = d.pop("classC", UNSET)
        class_c: SetDeviceProfileCapabilitiesResponseClassC | Unset
        if isinstance(_class_c, Unset):
            class_c = UNSET
        else:
            class_c = SetDeviceProfileCapabilitiesResponseClassC.from_dict(_class_c)

        _relay = d.pop("relay", UNSET)
        relay: SetDeviceProfileCapabilitiesResponseRelay | Unset
        if isinstance(_relay, Unset):
            relay = UNSET
        else:
            relay = SetDeviceProfileCapabilitiesResponseRelay.from_dict(_relay)

        def _parse_firmware_update(
            data: object,
        ) -> None | SetDeviceProfileCapabilitiesResponseFirmwareUpdate | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                firmware_update_type_0 = (
                    SetDeviceProfileCapabilitiesResponseFirmwareUpdate.from_dict(data)
                )

                return firmware_update_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | SetDeviceProfileCapabilitiesResponseFirmwareUpdate | Unset, data
            )

        firmware_update = _parse_firmware_update(d.pop("firmwareUpdate", UNSET))

        can_edit = d.pop("canEdit", UNSET)

        set_device_profile_capabilities_response = cls(
            id=id,
            name=name,
            region=region,
            mac_version=mac_version,
            uplink_interval=uplink_interval,
            class_b=class_b,
            class_c=class_c,
            relay=relay,
            firmware_update=firmware_update,
            can_edit=can_edit,
        )

        set_device_profile_capabilities_response.additional_properties = d
        return set_device_profile_capabilities_response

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

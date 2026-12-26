from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_device_announces_response_result_item_device_type import (
        ListDeviceAnnouncesResponseResultItemDeviceType,
    )


T = TypeVar("T", bound="ListDeviceAnnouncesResponseResultItem")


@_attrs_define
class ListDeviceAnnouncesResponseResultItem:
    """
    Attributes:
        gateway_id (str | Unset):
        gateway_name (str | Unset):
        mac (str | Unset):
        ip (None | str | Unset):
        hostname (None | str | Unset):
        package (None | str | Unset):
        firmware (None | str | Unset):
        device_type (ListDeviceAnnouncesResponseResultItemDeviceType | None | Unset):
        first_seen (datetime.datetime | Unset):
        last_seen (datetime.datetime | Unset):
    """

    gateway_id: str | Unset = UNSET
    gateway_name: str | Unset = UNSET
    mac: str | Unset = UNSET
    ip: None | str | Unset = UNSET
    hostname: None | str | Unset = UNSET
    package: None | str | Unset = UNSET
    firmware: None | str | Unset = UNSET
    device_type: ListDeviceAnnouncesResponseResultItemDeviceType | None | Unset = UNSET
    first_seen: datetime.datetime | Unset = UNSET
    last_seen: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_device_announces_response_result_item_device_type import (
            ListDeviceAnnouncesResponseResultItemDeviceType,  # noqa: PLC0415
        )

        gateway_id = self.gateway_id

        gateway_name = self.gateway_name

        mac = self.mac

        ip: None | str | Unset
        if isinstance(self.ip, Unset):
            ip = UNSET
        else:
            ip = self.ip

        hostname: None | str | Unset
        if isinstance(self.hostname, Unset):
            hostname = UNSET
        else:
            hostname = self.hostname

        package: None | str | Unset
        if isinstance(self.package, Unset):
            package = UNSET
        else:
            package = self.package

        firmware: None | str | Unset
        if isinstance(self.firmware, Unset):
            firmware = UNSET
        else:
            firmware = self.firmware

        device_type: dict[str, Any] | None | Unset
        if isinstance(self.device_type, Unset):
            device_type = UNSET
        elif isinstance(
            self.device_type, ListDeviceAnnouncesResponseResultItemDeviceType
        ):
            device_type = self.device_type.to_dict()
        else:
            device_type = self.device_type

        first_seen: str | Unset = UNSET
        if not isinstance(self.first_seen, Unset):
            first_seen = self.first_seen.isoformat()

        last_seen: str | Unset = UNSET
        if not isinstance(self.last_seen, Unset):
            last_seen = self.last_seen.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if gateway_name is not UNSET:
            field_dict["gatewayName"] = gateway_name
        if mac is not UNSET:
            field_dict["mac"] = mac
        if ip is not UNSET:
            field_dict["ip"] = ip
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if package is not UNSET:
            field_dict["package"] = package
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_device_announces_response_result_item_device_type import (
            ListDeviceAnnouncesResponseResultItemDeviceType,  # noqa: PLC0415
        )

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        gateway_name = d.pop("gatewayName", UNSET)

        mac = d.pop("mac", UNSET)

        def _parse_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip = _parse_ip(d.pop("ip", UNSET))

        def _parse_hostname(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hostname = _parse_hostname(d.pop("hostname", UNSET))

        def _parse_package(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package = _parse_package(d.pop("package", UNSET))

        def _parse_firmware(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        firmware = _parse_firmware(d.pop("firmware", UNSET))

        def _parse_device_type(
            data: object,
        ) -> ListDeviceAnnouncesResponseResultItemDeviceType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                device_type_type_0 = (
                    ListDeviceAnnouncesResponseResultItemDeviceType.from_dict(data)
                )

                return device_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListDeviceAnnouncesResponseResultItemDeviceType | None | Unset, data
            )

        device_type = _parse_device_type(d.pop("deviceType", UNSET))

        _first_seen = d.pop("firstSeen", UNSET)
        first_seen: datetime.datetime | Unset
        if isinstance(_first_seen, Unset):
            first_seen = UNSET
        else:
            first_seen = datetime.datetime.fromisoformat(_first_seen)

        _last_seen = d.pop("lastSeen", UNSET)
        last_seen: datetime.datetime | Unset
        if isinstance(_last_seen, Unset):
            last_seen = UNSET
        else:
            last_seen = datetime.datetime.fromisoformat(_last_seen)

        list_device_announces_response_result_item = cls(
            gateway_id=gateway_id,
            gateway_name=gateway_name,
            mac=mac,
            ip=ip,
            hostname=hostname,
            package=package,
            firmware=firmware,
            device_type=device_type,
            first_seen=first_seen,
            last_seen=last_seen,
        )

        list_device_announces_response_result_item.additional_properties = d
        return list_device_announces_response_result_item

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

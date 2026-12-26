from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_path import DevicePath
    from ..models.ip_device_hw import IpDeviceHw
    from ..models.result_item_2_state_type_0 import ResultItem2StateType0
    from ..models.result_item_2_tags import ResultItem2Tags


T = TypeVar("T", bound="ResultItem2")


@_attrs_define
class ResultItem2:
    """
    Attributes:
        dev_eui (str):
        transport (Literal['ip']):
        name (str):
        application_id (UUID):
        tenant_id (str):
        device_type_id (UUID):
        transports (list[str] | Unset):
        description (str | Unset):
        device_profile_id (None | Unset):
        tags (ResultItem2Tags | Unset):
        hw (IpDeviceHw | Unset): What the device said it was when it enrolled.
        firmware (None | str | Unset):
        manifest_hash (None | str | Unset):
        enrolled (bool | Unset): Whether it holds a certificate on record. False once revoked.
        enrolled_at (datetime.datetime | None | Unset):
        certificate_expires (datetime.datetime | None | Unset):
        online (bool | Unset):
        remote_allowed (bool | None | Unset): Whether the device takes remote commands now, as its state last said.
        state (None | ResultItem2StateType0 | Unset): The device's last retained state document (docs/device-protocol.md
            section 4).
        state_at (datetime.datetime | None | Unset):
        last_session_at (datetime.datetime | None | Unset):
        device_type_name (str | Unset):
        path (DevicePath | None | Unset):
    """

    dev_eui: str
    transport: Literal["ip"]
    name: str
    application_id: UUID
    tenant_id: str
    device_type_id: UUID
    transports: list[str] | Unset = UNSET
    description: str | Unset = UNSET
    device_profile_id: None | Unset = UNSET
    tags: ResultItem2Tags | Unset = UNSET
    hw: IpDeviceHw | Unset = UNSET
    firmware: None | str | Unset = UNSET
    manifest_hash: None | str | Unset = UNSET
    enrolled: bool | Unset = UNSET
    enrolled_at: datetime.datetime | None | Unset = UNSET
    certificate_expires: datetime.datetime | None | Unset = UNSET
    online: bool | Unset = UNSET
    remote_allowed: bool | None | Unset = UNSET
    state: None | ResultItem2StateType0 | Unset = UNSET
    state_at: datetime.datetime | None | Unset = UNSET
    last_session_at: datetime.datetime | None | Unset = UNSET
    device_type_name: str | Unset = UNSET
    path: DevicePath | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_path import DevicePath  # noqa: PLC0415
        from ..models.result_item_2_state_type_0 import ResultItem2StateType0  # noqa: PLC0415

        dev_eui = self.dev_eui

        transport = self.transport

        name = self.name

        application_id = str(self.application_id)

        tenant_id = self.tenant_id

        device_type_id = str(self.device_type_id)

        transports: list[str] | Unset = UNSET
        if not isinstance(self.transports, Unset):
            transports = self.transports

        description = self.description

        device_profile_id = self.device_profile_id

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        hw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hw, Unset):
            hw = self.hw.to_dict()

        firmware: None | str | Unset
        if isinstance(self.firmware, Unset):
            firmware = UNSET
        else:
            firmware = self.firmware

        manifest_hash: None | str | Unset
        if isinstance(self.manifest_hash, Unset):
            manifest_hash = UNSET
        else:
            manifest_hash = self.manifest_hash

        enrolled = self.enrolled

        enrolled_at: None | str | Unset
        if isinstance(self.enrolled_at, Unset):
            enrolled_at = UNSET
        elif isinstance(self.enrolled_at, datetime.datetime):
            enrolled_at = self.enrolled_at.isoformat()
        else:
            enrolled_at = self.enrolled_at

        certificate_expires: None | str | Unset
        if isinstance(self.certificate_expires, Unset):
            certificate_expires = UNSET
        elif isinstance(self.certificate_expires, datetime.datetime):
            certificate_expires = self.certificate_expires.isoformat()
        else:
            certificate_expires = self.certificate_expires

        online = self.online

        remote_allowed: bool | None | Unset
        if isinstance(self.remote_allowed, Unset):
            remote_allowed = UNSET
        else:
            remote_allowed = self.remote_allowed

        state: dict[str, Any] | None | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(self.state, ResultItem2StateType0):
            state = self.state.to_dict()
        else:
            state = self.state

        state_at: None | str | Unset
        if isinstance(self.state_at, Unset):
            state_at = UNSET
        elif isinstance(self.state_at, datetime.datetime):
            state_at = self.state_at.isoformat()
        else:
            state_at = self.state_at

        last_session_at: None | str | Unset
        if isinstance(self.last_session_at, Unset):
            last_session_at = UNSET
        elif isinstance(self.last_session_at, datetime.datetime):
            last_session_at = self.last_session_at.isoformat()
        else:
            last_session_at = self.last_session_at

        device_type_name = self.device_type_name

        path: dict[str, Any] | None | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        elif isinstance(self.path, DevicePath):
            path = self.path.to_dict()
        else:
            path = self.path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "transport": transport,
                "name": name,
                "applicationId": application_id,
                "tenantId": tenant_id,
                "deviceTypeId": device_type_id,
            }
        )
        if transports is not UNSET:
            field_dict["transports"] = transports
        if description is not UNSET:
            field_dict["description"] = description
        if device_profile_id is not UNSET:
            field_dict["deviceProfileId"] = device_profile_id
        if tags is not UNSET:
            field_dict["tags"] = tags
        if hw is not UNSET:
            field_dict["hw"] = hw
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if manifest_hash is not UNSET:
            field_dict["manifestHash"] = manifest_hash
        if enrolled is not UNSET:
            field_dict["enrolled"] = enrolled
        if enrolled_at is not UNSET:
            field_dict["enrolledAt"] = enrolled_at
        if certificate_expires is not UNSET:
            field_dict["certificateExpires"] = certificate_expires
        if online is not UNSET:
            field_dict["online"] = online
        if remote_allowed is not UNSET:
            field_dict["remoteAllowed"] = remote_allowed
        if state is not UNSET:
            field_dict["state"] = state
        if state_at is not UNSET:
            field_dict["stateAt"] = state_at
        if last_session_at is not UNSET:
            field_dict["lastSessionAt"] = last_session_at
        if device_type_name is not UNSET:
            field_dict["deviceTypeName"] = device_type_name
        if path is not UNSET:
            field_dict["path"] = path

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_path import DevicePath  # noqa: PLC0415
        from ..models.ip_device_hw import IpDeviceHw  # noqa: PLC0415
        from ..models.result_item_2_state_type_0 import ResultItem2StateType0  # noqa: PLC0415
        from ..models.result_item_2_tags import ResultItem2Tags  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        transport = cast(Literal["ip"], d.pop("transport"))
        if transport != "ip":
            raise ValueError(f"transport must match const 'ip', got '{transport}'")

        name = d.pop("name")

        application_id = UUID(d.pop("applicationId"))

        tenant_id = d.pop("tenantId")

        device_type_id = UUID(d.pop("deviceTypeId"))

        transports = cast(list[str], d.pop("transports", UNSET))

        description = d.pop("description", UNSET)

        device_profile_id = d.pop("deviceProfileId", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: ResultItem2Tags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = ResultItem2Tags.from_dict(_tags)

        _hw = d.pop("hw", UNSET)
        hw: IpDeviceHw | Unset
        if isinstance(_hw, Unset):
            hw = UNSET
        else:
            hw = IpDeviceHw.from_dict(_hw)

        def _parse_firmware(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        firmware = _parse_firmware(d.pop("firmware", UNSET))

        def _parse_manifest_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        manifest_hash = _parse_manifest_hash(d.pop("manifestHash", UNSET))

        enrolled = d.pop("enrolled", UNSET)

        def _parse_enrolled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                enrolled_at_type_0 = datetime.datetime.fromisoformat(data)

                return enrolled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        enrolled_at = _parse_enrolled_at(d.pop("enrolledAt", UNSET))

        def _parse_certificate_expires(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                certificate_expires_type_0 = datetime.datetime.fromisoformat(data)

                return certificate_expires_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        certificate_expires = _parse_certificate_expires(
            d.pop("certificateExpires", UNSET)
        )

        online = d.pop("online", UNSET)

        def _parse_remote_allowed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        remote_allowed = _parse_remote_allowed(d.pop("remoteAllowed", UNSET))

        def _parse_state(data: object) -> None | ResultItem2StateType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                state_type_0 = ResultItem2StateType0.from_dict(data)

                return state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResultItem2StateType0 | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_state_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_at_type_0 = datetime.datetime.fromisoformat(data)

                return state_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        state_at = _parse_state_at(d.pop("stateAt", UNSET))

        def _parse_last_session_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_session_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_session_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_session_at = _parse_last_session_at(d.pop("lastSessionAt", UNSET))

        device_type_name = d.pop("deviceTypeName", UNSET)

        def _parse_path(data: object) -> DevicePath | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                path_type_0 = DevicePath.from_dict(data)

                return path_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DevicePath | None | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        result_item_2 = cls(
            dev_eui=dev_eui,
            transport=transport,
            name=name,
            application_id=application_id,
            tenant_id=tenant_id,
            device_type_id=device_type_id,
            transports=transports,
            description=description,
            device_profile_id=device_profile_id,
            tags=tags,
            hw=hw,
            firmware=firmware,
            manifest_hash=manifest_hash,
            enrolled=enrolled,
            enrolled_at=enrolled_at,
            certificate_expires=certificate_expires,
            online=online,
            remote_allowed=remote_allowed,
            state=state,
            state_at=state_at,
            last_session_at=last_session_at,
            device_type_name=device_type_name,
            path=path,
        )

        result_item_2.additional_properties = d
        return result_item_2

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

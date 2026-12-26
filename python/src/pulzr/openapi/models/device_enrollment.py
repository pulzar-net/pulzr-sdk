from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_enrollment_state import (
    DeviceEnrollmentState,
    check_device_enrollment_state,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceEnrollment")


@_attrs_define
class DeviceEnrollment:
    """
    Attributes:
        id (int | Unset):
        application_id (UUID | Unset):
        device_type_id (UUID | Unset):
        name (None | str | Unset):
        dev_eui (None | str | Unset): Set for a re-enrollment of a registered device.
        created_by (None | str | Unset):
        created_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | Unset):
        state (DeviceEnrollmentState | Unset):
        code (str | Unset): Only when it is issued, e.g. PZ-4K7Q-9XMD.
        qr (str | Unset): The code as an SVG QR code. Only when it is issued.
    """

    id: int | Unset = UNSET
    application_id: UUID | Unset = UNSET
    device_type_id: UUID | Unset = UNSET
    name: None | str | Unset = UNSET
    dev_eui: None | str | Unset = UNSET
    created_by: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    state: DeviceEnrollmentState | Unset = UNSET
    code: str | Unset = UNSET
    qr: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        device_type_id: str | Unset = UNSET
        if not isinstance(self.device_type_id, Unset):
            device_type_id = str(self.device_type_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        dev_eui: None | str | Unset
        if isinstance(self.dev_eui, Unset):
            dev_eui = UNSET
        else:
            dev_eui = self.dev_eui

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        code = self.code

        qr = self.qr

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if name is not UNSET:
            field_dict["name"] = name
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if state is not UNSET:
            field_dict["state"] = state
        if code is not UNSET:
            field_dict["code"] = code
        if qr is not UNSET:
            field_dict["qr"] = qr

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id, Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)

        _device_type_id = d.pop("deviceTypeId", UNSET)
        device_type_id: UUID | Unset
        if isinstance(_device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = UUID(_device_type_id)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_dev_eui(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dev_eui = _parse_dev_eui(d.pop("devEui", UNSET))

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        _state = d.pop("state", UNSET)
        state: DeviceEnrollmentState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_device_enrollment_state(_state)

        code = d.pop("code", UNSET)

        qr = d.pop("qr", UNSET)

        device_enrollment = cls(
            id=id,
            application_id=application_id,
            device_type_id=device_type_id,
            name=name,
            dev_eui=dev_eui,
            created_by=created_by,
            created_at=created_at,
            expires_at=expires_at,
            state=state,
            code=code,
            qr=qr,
        )

        device_enrollment.additional_properties = d
        return device_enrollment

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

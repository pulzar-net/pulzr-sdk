from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_transfer_direction import (
    DeviceTransferDirection,
    check_device_transfer_direction,
)
from ..models.device_transfer_scope import (
    DeviceTransferScope,
    check_device_transfer_scope,
)
from ..models.device_transfer_status import (
    DeviceTransferStatus,
    check_device_transfer_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_transfer_application import DeviceTransferApplication
    from ..models.device_transfer_device import DeviceTransferDevice
    from ..models.device_transfer_from import DeviceTransferFrom
    from ..models.device_transfer_to import DeviceTransferTo


T = TypeVar("T", bound="DeviceTransfer")


@_attrs_define
class DeviceTransfer:
    """
    Attributes:
        id (UUID | Unset):
        direction (DeviceTransferDirection | Unset):
        from_ (DeviceTransferFrom | Unset):
        to (DeviceTransferTo | Unset):
        scope (DeviceTransferScope | Unset):
        application (DeviceTransferApplication | None | Unset):
        confirm (str | Unset): What both sides type to offer and to accept.
        note (None | str | Unset):
        status (DeviceTransferStatus | Unset):
        offered_by (str | Unset):
        offered_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | Unset):
        decided_by (None | str | Unset):
        decided_at (datetime.datetime | None | Unset):
        to_application_id (None | str | Unset):
        failure (None | str | Unset):
        keys_rotated (bool | Unset): Always false. Devices move with their AppKey and session keys, so the sender could
            still join them or read their traffic until they are re-keyed.
        device_count (int | Unset):
        devices (list[DeviceTransferDevice] | Unset):
    """

    id: UUID | Unset = UNSET
    direction: DeviceTransferDirection | Unset = UNSET
    from_: DeviceTransferFrom | Unset = UNSET
    to: DeviceTransferTo | Unset = UNSET
    scope: DeviceTransferScope | Unset = UNSET
    application: DeviceTransferApplication | None | Unset = UNSET
    confirm: str | Unset = UNSET
    note: None | str | Unset = UNSET
    status: DeviceTransferStatus | Unset = UNSET
    offered_by: str | Unset = UNSET
    offered_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    decided_by: None | str | Unset = UNSET
    decided_at: datetime.datetime | None | Unset = UNSET
    to_application_id: None | str | Unset = UNSET
    failure: None | str | Unset = UNSET
    keys_rotated: bool | Unset = UNSET
    device_count: int | Unset = UNSET
    devices: list[DeviceTransferDevice] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_transfer_application import DeviceTransferApplication  # noqa: PLC0415

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction

        from_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.to_dict()

        to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.to_dict()

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope

        application: dict[str, Any] | None | Unset
        if isinstance(self.application, Unset):
            application = UNSET
        elif isinstance(self.application, DeviceTransferApplication):
            application = self.application.to_dict()
        else:
            application = self.application

        confirm = self.confirm

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        offered_by = self.offered_by

        offered_at: str | Unset = UNSET
        if not isinstance(self.offered_at, Unset):
            offered_at = self.offered_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        decided_by: None | str | Unset
        if isinstance(self.decided_by, Unset):
            decided_by = UNSET
        else:
            decided_by = self.decided_by

        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        to_application_id: None | str | Unset
        if isinstance(self.to_application_id, Unset):
            to_application_id = UNSET
        else:
            to_application_id = self.to_application_id

        failure: None | str | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        else:
            failure = self.failure

        keys_rotated = self.keys_rotated

        device_count = self.device_count

        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if direction is not UNSET:
            field_dict["direction"] = direction
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if scope is not UNSET:
            field_dict["scope"] = scope
        if application is not UNSET:
            field_dict["application"] = application
        if confirm is not UNSET:
            field_dict["confirm"] = confirm
        if note is not UNSET:
            field_dict["note"] = note
        if status is not UNSET:
            field_dict["status"] = status
        if offered_by is not UNSET:
            field_dict["offeredBy"] = offered_by
        if offered_at is not UNSET:
            field_dict["offeredAt"] = offered_at
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if decided_by is not UNSET:
            field_dict["decidedBy"] = decided_by
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at
        if to_application_id is not UNSET:
            field_dict["toApplicationId"] = to_application_id
        if failure is not UNSET:
            field_dict["failure"] = failure
        if keys_rotated is not UNSET:
            field_dict["keysRotated"] = keys_rotated
        if device_count is not UNSET:
            field_dict["deviceCount"] = device_count
        if devices is not UNSET:
            field_dict["devices"] = devices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_transfer_application import DeviceTransferApplication  # noqa: PLC0415
        from ..models.device_transfer_device import DeviceTransferDevice  # noqa: PLC0415
        from ..models.device_transfer_from import DeviceTransferFrom  # noqa: PLC0415
        from ..models.device_transfer_to import DeviceTransferTo  # noqa: PLC0415

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        _direction = d.pop("direction", UNSET)
        direction: DeviceTransferDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = check_device_transfer_direction(_direction)

        _from_ = d.pop("from", UNSET)
        from_: DeviceTransferFrom | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = DeviceTransferFrom.from_dict(_from_)

        _to = d.pop("to", UNSET)
        to: DeviceTransferTo | Unset
        if isinstance(_to, Unset):
            to = UNSET
        else:
            to = DeviceTransferTo.from_dict(_to)

        _scope = d.pop("scope", UNSET)
        scope: DeviceTransferScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = check_device_transfer_scope(_scope)

        def _parse_application(
            data: object,
        ) -> DeviceTransferApplication | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                application_type_0 = DeviceTransferApplication.from_dict(data)

                return application_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceTransferApplication | None | Unset, data)

        application = _parse_application(d.pop("application", UNSET))

        confirm = d.pop("confirm", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        _status = d.pop("status", UNSET)
        status: DeviceTransferStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_device_transfer_status(_status)

        offered_by = d.pop("offeredBy", UNSET)

        _offered_at = d.pop("offeredAt", UNSET)
        offered_at: datetime.datetime | Unset
        if isinstance(_offered_at, Unset):
            offered_at = UNSET
        else:
            offered_at = datetime.datetime.fromisoformat(_offered_at)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        def _parse_decided_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        decided_by = _parse_decided_by(d.pop("decidedBy", UNSET))

        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)

                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decidedAt", UNSET))

        def _parse_to_application_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to_application_id = _parse_to_application_id(d.pop("toApplicationId", UNSET))

        def _parse_failure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        keys_rotated = d.pop("keysRotated", UNSET)

        device_count = d.pop("deviceCount", UNSET)

        _devices = d.pop("devices", UNSET)
        devices: list[DeviceTransferDevice] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = DeviceTransferDevice.from_dict(devices_item_data)

                devices.append(devices_item)

        device_transfer = cls(
            id=id,
            direction=direction,
            from_=from_,
            to=to,
            scope=scope,
            application=application,
            confirm=confirm,
            note=note,
            status=status,
            offered_by=offered_by,
            offered_at=offered_at,
            expires_at=expires_at,
            decided_by=decided_by,
            decided_at=decided_at,
            to_application_id=to_application_id,
            failure=failure,
            keys_rotated=keys_rotated,
            device_count=device_count,
            devices=devices,
        )

        device_transfer.additional_properties = d
        return device_transfer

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.registry_label_status import (
    RegistryLabelStatus,
    check_registry_label_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RegistryLabel")


@_attrs_define
class RegistryLabel:
    """A registry entry with its claim code, in the one response that has it.

    Attributes:
        id (UUID | Unset):
        dev_eui (str | Unset):
        join_eui (str | Unset):
        device_type_id (None | str | Unset):
        profile_id (str | Unset): TR005 ProfileID.
        serial (None | str | Unset):
        name (None | str | Unset):
        status (RegistryLabelStatus | Unset):
        valid_until (datetime.datetime | None | Unset):
        claimed_at (datetime.datetime | None | Unset):
        keys_rotated (bool | Unset):
        released (bool | Unset): Listed by the org that released it rather than imported.
        created_by (None | str | Unset):
        created_at (datetime.datetime | Unset):
        claim_code (str | Unset):
        claim_code_grouped (str | Unset):
        qr (str | Unset): The TR005 text for the label.
        qr_svg (str | Unset): The QR code as an SVG document.
    """

    id: UUID | Unset = UNSET
    dev_eui: str | Unset = UNSET
    join_eui: str | Unset = UNSET
    device_type_id: None | str | Unset = UNSET
    profile_id: str | Unset = UNSET
    serial: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    status: RegistryLabelStatus | Unset = UNSET
    valid_until: datetime.datetime | None | Unset = UNSET
    claimed_at: datetime.datetime | None | Unset = UNSET
    keys_rotated: bool | Unset = UNSET
    released: bool | Unset = UNSET
    created_by: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    claim_code: str | Unset = UNSET
    claim_code_grouped: str | Unset = UNSET
    qr: str | Unset = UNSET
    qr_svg: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        dev_eui = self.dev_eui

        join_eui = self.join_eui

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        profile_id = self.profile_id

        serial: None | str | Unset
        if isinstance(self.serial, Unset):
            serial = UNSET
        else:
            serial = self.serial

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        valid_until: None | str | Unset
        if isinstance(self.valid_until, Unset):
            valid_until = UNSET
        elif isinstance(self.valid_until, datetime.datetime):
            valid_until = self.valid_until.isoformat()
        else:
            valid_until = self.valid_until

        claimed_at: None | str | Unset
        if isinstance(self.claimed_at, Unset):
            claimed_at = UNSET
        elif isinstance(self.claimed_at, datetime.datetime):
            claimed_at = self.claimed_at.isoformat()
        else:
            claimed_at = self.claimed_at

        keys_rotated = self.keys_rotated

        released = self.released

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        claim_code = self.claim_code

        claim_code_grouped = self.claim_code_grouped

        qr = self.qr

        qr_svg = self.qr_svg

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if join_eui is not UNSET:
            field_dict["joinEui"] = join_eui
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if serial is not UNSET:
            field_dict["serial"] = serial
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if valid_until is not UNSET:
            field_dict["validUntil"] = valid_until
        if claimed_at is not UNSET:
            field_dict["claimedAt"] = claimed_at
        if keys_rotated is not UNSET:
            field_dict["keysRotated"] = keys_rotated
        if released is not UNSET:
            field_dict["released"] = released
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if claim_code is not UNSET:
            field_dict["claimCode"] = claim_code
        if claim_code_grouped is not UNSET:
            field_dict["claimCodeGrouped"] = claim_code_grouped
        if qr is not UNSET:
            field_dict["qr"] = qr
        if qr_svg is not UNSET:
            field_dict["qrSvg"] = qr_svg

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        dev_eui = d.pop("devEui", UNSET)

        join_eui = d.pop("joinEui", UNSET)

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        profile_id = d.pop("profileId", UNSET)

        def _parse_serial(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial = _parse_serial(d.pop("serial", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        _status = d.pop("status", UNSET)
        status: RegistryLabelStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_registry_label_status(_status)

        def _parse_valid_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_until_type_0 = datetime.datetime.fromisoformat(data)

                return valid_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        valid_until = _parse_valid_until(d.pop("validUntil", UNSET))

        def _parse_claimed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                claimed_at_type_0 = datetime.datetime.fromisoformat(data)

                return claimed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        claimed_at = _parse_claimed_at(d.pop("claimedAt", UNSET))

        keys_rotated = d.pop("keysRotated", UNSET)

        released = d.pop("released", UNSET)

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

        claim_code = d.pop("claimCode", UNSET)

        claim_code_grouped = d.pop("claimCodeGrouped", UNSET)

        qr = d.pop("qr", UNSET)

        qr_svg = d.pop("qrSvg", UNSET)

        registry_label = cls(
            id=id,
            dev_eui=dev_eui,
            join_eui=join_eui,
            device_type_id=device_type_id,
            profile_id=profile_id,
            serial=serial,
            name=name,
            status=status,
            valid_until=valid_until,
            claimed_at=claimed_at,
            keys_rotated=keys_rotated,
            released=released,
            created_by=created_by,
            created_at=created_at,
            claim_code=claim_code,
            claim_code_grouped=claim_code_grouped,
            qr=qr,
            qr_svg=qr_svg,
        )

        registry_label.additional_properties = d
        return registry_label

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

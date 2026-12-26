from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_transfer_direction import (
    GatewayTransferDirection,
    check_gateway_transfer_direction,
)
from ..models.gateway_transfer_status import (
    GatewayTransferStatus,
    check_gateway_transfer_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_transfer_from import GatewayTransferFrom
    from ..models.gateway_transfer_to import GatewayTransferTo


T = TypeVar("T", bound="GatewayTransfer")


@_attrs_define
class GatewayTransfer:
    """
    Attributes:
        id (UUID):
        gateway_id (str):
        status (GatewayTransferStatus):
        by_staff (bool | Unset): Network staff offered a gateway no organization owned.
        gateway_name (None | str | Unset):
        from_ (GatewayTransferFrom | None | Unset):
        to (GatewayTransferTo | Unset):
        direction (GatewayTransferDirection | Unset):
        note (None | str | Unset):
        offered_by (None | str | Unset):
        offered_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | Unset):
        decided_by (None | str | Unset):
        decided_at (datetime.datetime | None | Unset):
        failure (None | str | Unset):
        warnings (list[str] | Unset):
    """

    id: UUID
    gateway_id: str
    status: GatewayTransferStatus
    by_staff: bool | Unset = UNSET
    gateway_name: None | str | Unset = UNSET
    from_: GatewayTransferFrom | None | Unset = UNSET
    to: GatewayTransferTo | Unset = UNSET
    direction: GatewayTransferDirection | Unset = UNSET
    note: None | str | Unset = UNSET
    offered_by: None | str | Unset = UNSET
    offered_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    decided_by: None | str | Unset = UNSET
    decided_at: datetime.datetime | None | Unset = UNSET
    failure: None | str | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gateway_transfer_from import GatewayTransferFrom  # noqa: PLC0415

        id = str(self.id)

        gateway_id = self.gateway_id

        status: str = self.status

        by_staff = self.by_staff

        gateway_name: None | str | Unset
        if isinstance(self.gateway_name, Unset):
            gateway_name = UNSET
        else:
            gateway_name = self.gateway_name

        from_: dict[str, Any] | None | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        elif isinstance(self.from_, GatewayTransferFrom):
            from_ = self.from_.to_dict()
        else:
            from_ = self.from_

        to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.to_dict()

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        offered_by: None | str | Unset
        if isinstance(self.offered_by, Unset):
            offered_by = UNSET
        else:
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

        failure: None | str | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        else:
            failure = self.failure

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "gatewayId": gateway_id,
                "status": status,
            }
        )
        if by_staff is not UNSET:
            field_dict["byStaff"] = by_staff
        if gateway_name is not UNSET:
            field_dict["gatewayName"] = gateway_name
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if direction is not UNSET:
            field_dict["direction"] = direction
        if note is not UNSET:
            field_dict["note"] = note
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
        if failure is not UNSET:
            field_dict["failure"] = failure
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_transfer_from import GatewayTransferFrom  # noqa: PLC0415
        from ..models.gateway_transfer_to import GatewayTransferTo  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        gateway_id = d.pop("gatewayId")

        status = check_gateway_transfer_status(d.pop("status"))

        by_staff = d.pop("byStaff", UNSET)

        def _parse_gateway_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_name = _parse_gateway_name(d.pop("gatewayName", UNSET))

        def _parse_from_(data: object) -> GatewayTransferFrom | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                from_type_0 = GatewayTransferFrom.from_dict(data)

                return from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayTransferFrom | None | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))

        _to = d.pop("to", UNSET)
        to: GatewayTransferTo | Unset
        if isinstance(_to, Unset):
            to = UNSET
        else:
            to = GatewayTransferTo.from_dict(_to)

        _direction = d.pop("direction", UNSET)
        direction: GatewayTransferDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = check_gateway_transfer_direction(_direction)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_offered_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offered_by = _parse_offered_by(d.pop("offeredBy", UNSET))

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

        def _parse_failure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        warnings = cast(list[str], d.pop("warnings", UNSET))

        gateway_transfer = cls(
            id=id,
            gateway_id=gateway_id,
            status=status,
            by_staff=by_staff,
            gateway_name=gateway_name,
            from_=from_,
            to=to,
            direction=direction,
            note=note,
            offered_by=offered_by,
            offered_at=offered_at,
            expires_at=expires_at,
            decided_by=decided_by,
            decided_at=decided_at,
            failure=failure,
            warnings=warnings,
        )

        gateway_transfer.additional_properties = d
        return gateway_transfer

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

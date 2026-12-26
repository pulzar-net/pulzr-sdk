from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.relay_status_status import RelayStatusStatus, check_relay_status_status
from ..types import UNSET, Unset

T = TypeVar("T", bound="RelayStatus")


@_attrs_define
class RelayStatus:
    """Where one message relayed to a Bluetooth device through a gateway has got to.

    Attributes:
        seq (int):
        status (RelayStatusStatus):
        created_at (datetime.datetime):
        gateway_id (None | str | Unset):
        cause (int | None | str | Unset):
        cause_text (None | str | Unset):
        result (Any | Unset): The beacon's answer, when it gave one.
        requested_by (None | str | Unset):
        finished_at (datetime.datetime | None | Unset):
    """

    seq: int
    status: RelayStatusStatus
    created_at: datetime.datetime
    gateway_id: None | str | Unset = UNSET
    cause: int | None | str | Unset = UNSET
    cause_text: None | str | Unset = UNSET
    result: Any | Unset = UNSET
    requested_by: None | str | Unset = UNSET
    finished_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        seq = self.seq

        status: str = self.status

        created_at = self.created_at.isoformat()

        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id

        cause: int | None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        else:
            cause = self.cause

        cause_text: None | str | Unset
        if isinstance(self.cause_text, Unset):
            cause_text = UNSET
        else:
            cause_text = self.cause_text

        result = self.result

        requested_by: None | str | Unset
        if isinstance(self.requested_by, Unset):
            requested_by = UNSET
        else:
            requested_by = self.requested_by

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seq": seq,
                "status": status,
                "createdAt": created_at,
            }
        )
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if cause is not UNSET:
            field_dict["cause"] = cause
        if cause_text is not UNSET:
            field_dict["causeText"] = cause_text
        if result is not UNSET:
            field_dict["result"] = result
        if requested_by is not UNSET:
            field_dict["requestedBy"] = requested_by
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        seq = d.pop("seq")

        status = check_relay_status_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))

        def _parse_cause(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))

        def _parse_cause_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cause_text = _parse_cause_text(d.pop("causeText", UNSET))

        result = d.pop("result", UNSET)

        def _parse_requested_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requested_by = _parse_requested_by(d.pop("requestedBy", UNSET))

        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finishedAt", UNSET))

        relay_status = cls(
            seq=seq,
            status=status,
            created_at=created_at,
            gateway_id=gateway_id,
            cause=cause,
            cause_text=cause_text,
            result=result,
            requested_by=requested_by,
            finished_at=finished_at,
        )

        relay_status.additional_properties = d
        return relay_status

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

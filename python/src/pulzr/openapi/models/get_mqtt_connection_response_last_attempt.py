from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_mqtt_connection_response_last_attempt_outcome import (
    GetMqttConnectionResponseLastAttemptOutcome,
    check_get_mqtt_connection_response_last_attempt_outcome,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetMqttConnectionResponseLastAttempt")


@_attrs_define
class GetMqttConnectionResponseLastAttempt:
    """
    Attributes:
        at (datetime.datetime | Unset):
        outcome (GetMqttConnectionResponseLastAttemptOutcome | Unset):
        client_id (None | str | Unset):
        reason (None | str | Unset):
    """

    at: datetime.datetime | Unset = UNSET
    outcome: GetMqttConnectionResponseLastAttemptOutcome | Unset = UNSET
    client_id: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        client_id: None | str | Unset
        if isinstance(self.client_id, Unset):
            client_id = UNSET
        else:
            client_id = self.client_id

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        _outcome = d.pop("outcome", UNSET)
        outcome: GetMqttConnectionResponseLastAttemptOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_get_mqtt_connection_response_last_attempt_outcome(_outcome)

        def _parse_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_id = _parse_client_id(d.pop("clientId", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        get_mqtt_connection_response_last_attempt = cls(
            at=at,
            outcome=outcome,
            client_id=client_id,
            reason=reason,
        )

        get_mqtt_connection_response_last_attempt.additional_properties = d
        return get_mqtt_connection_response_last_attempt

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

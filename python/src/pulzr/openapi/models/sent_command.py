from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sent_command_state_type_0 import (
    SentCommandStateType0,
    check_sent_command_state_type_0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.relay_status import RelayStatus
    from ..models.sent_command_params import SentCommandParams


T = TypeVar("T", bound="SentCommand")


@_attrs_define
class SentCommand:
    """
    Attributes:
        id (int):
        sent_at (datetime.datetime):
        command_id (str):
        title (str):
        params (SentCommandParams):
        f_port (int): 0 for a relayed Bluetooth command.
        payload (str): Base64 of exactly what was queued.
        confirmed (bool):
        queue_id (None | str): The LNS queue item id, or the relay sequence for Bluetooth.
        sent_by (None | str):
        relay (None | RelayStatus):
        state (None | SentCommandStateType0 | Unset): LoRaWAN only. sent: a gateway transmitted it (the LNS's txack).
            accepted or refused: the device's own answer, for a type that sends one (a
            Sensor LoRa's FF 04 + cause). Null for a relayed command; see `relay`.
        delivered_at (datetime.datetime | None | Unset): When a gateway first transmitted it.
        f_cnt_down (int | None | Unset): The downlink frame counter it went out on.
        acked_at (datetime.datetime | None | Unset): Confirmed downlinks only. When the device's acknowledgement (or its
            absence) was reported.
        acknowledged (bool | None | Unset):
        answered_at (datetime.datetime | None | Unset): When the device answered it.
        answer_cause (int | None | Unset): The device's cause code. 0 is success.
    """

    id: int
    sent_at: datetime.datetime
    command_id: str
    title: str
    params: SentCommandParams
    f_port: int
    payload: str
    confirmed: bool
    queue_id: None | str
    sent_by: None | str
    relay: None | RelayStatus
    state: None | SentCommandStateType0 | Unset = UNSET
    delivered_at: datetime.datetime | None | Unset = UNSET
    f_cnt_down: int | None | Unset = UNSET
    acked_at: datetime.datetime | None | Unset = UNSET
    acknowledged: bool | None | Unset = UNSET
    answered_at: datetime.datetime | None | Unset = UNSET
    answer_cause: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.relay_status import RelayStatus  # noqa: PLC0415

        id = self.id

        sent_at = self.sent_at.isoformat()

        command_id = self.command_id

        title = self.title

        params = self.params.to_dict()

        f_port = self.f_port

        payload = self.payload

        confirmed = self.confirmed

        queue_id: None | str
        queue_id = self.queue_id

        sent_by: None | str
        sent_by = self.sent_by

        relay: dict[str, Any] | None
        if isinstance(self.relay, RelayStatus):
            relay = self.relay.to_dict()
        else:
            relay = self.relay

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(self.state, str):
            state = self.state
        else:
            state = self.state

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        f_cnt_down: int | None | Unset
        if isinstance(self.f_cnt_down, Unset):
            f_cnt_down = UNSET
        else:
            f_cnt_down = self.f_cnt_down

        acked_at: None | str | Unset
        if isinstance(self.acked_at, Unset):
            acked_at = UNSET
        elif isinstance(self.acked_at, datetime.datetime):
            acked_at = self.acked_at.isoformat()
        else:
            acked_at = self.acked_at

        acknowledged: bool | None | Unset
        if isinstance(self.acknowledged, Unset):
            acknowledged = UNSET
        else:
            acknowledged = self.acknowledged

        answered_at: None | str | Unset
        if isinstance(self.answered_at, Unset):
            answered_at = UNSET
        elif isinstance(self.answered_at, datetime.datetime):
            answered_at = self.answered_at.isoformat()
        else:
            answered_at = self.answered_at

        answer_cause: int | None | Unset
        if isinstance(self.answer_cause, Unset):
            answer_cause = UNSET
        else:
            answer_cause = self.answer_cause

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "sentAt": sent_at,
                "commandId": command_id,
                "title": title,
                "params": params,
                "fPort": f_port,
                "payload": payload,
                "confirmed": confirmed,
                "queueId": queue_id,
                "sentBy": sent_by,
                "relay": relay,
            }
        )
        if state is not UNSET:
            field_dict["state"] = state
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at
        if f_cnt_down is not UNSET:
            field_dict["fCntDown"] = f_cnt_down
        if acked_at is not UNSET:
            field_dict["ackedAt"] = acked_at
        if acknowledged is not UNSET:
            field_dict["acknowledged"] = acknowledged
        if answered_at is not UNSET:
            field_dict["answeredAt"] = answered_at
        if answer_cause is not UNSET:
            field_dict["answerCause"] = answer_cause

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.relay_status import RelayStatus  # noqa: PLC0415
        from ..models.sent_command_params import SentCommandParams  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        sent_at = datetime.datetime.fromisoformat(d.pop("sentAt"))

        command_id = d.pop("commandId")

        title = d.pop("title")

        params = SentCommandParams.from_dict(d.pop("params"))

        f_port = d.pop("fPort")

        payload = d.pop("payload")

        confirmed = d.pop("confirmed")

        def _parse_queue_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        queue_id = _parse_queue_id(d.pop("queueId"))

        def _parse_sent_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sent_by = _parse_sent_by(d.pop("sentBy"))

        def _parse_relay(data: object) -> None | RelayStatus:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                relay_type_0 = RelayStatus.from_dict(data)

                return relay_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RelayStatus, data)

        relay = _parse_relay(d.pop("relay"))

        def _parse_state(data: object) -> None | SentCommandStateType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_0 = check_sent_command_state_type_0(data)

                return state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SentCommandStateType0 | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)

                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        delivered_at = _parse_delivered_at(d.pop("deliveredAt", UNSET))

        def _parse_f_cnt_down(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        f_cnt_down = _parse_f_cnt_down(d.pop("fCntDown", UNSET))

        def _parse_acked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acked_at_type_0 = datetime.datetime.fromisoformat(data)

                return acked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        acked_at = _parse_acked_at(d.pop("ackedAt", UNSET))

        def _parse_acknowledged(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        acknowledged = _parse_acknowledged(d.pop("acknowledged", UNSET))

        def _parse_answered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answered_at_type_0 = datetime.datetime.fromisoformat(data)

                return answered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        answered_at = _parse_answered_at(d.pop("answeredAt", UNSET))

        def _parse_answer_cause(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        answer_cause = _parse_answer_cause(d.pop("answerCause", UNSET))

        sent_command = cls(
            id=id,
            sent_at=sent_at,
            command_id=command_id,
            title=title,
            params=params,
            f_port=f_port,
            payload=payload,
            confirmed=confirmed,
            queue_id=queue_id,
            sent_by=sent_by,
            relay=relay,
            state=state,
            delivered_at=delivered_at,
            f_cnt_down=f_cnt_down,
            acked_at=acked_at,
            acknowledged=acknowledged,
            answered_at=answered_at,
            answer_cause=answer_cause,
        )

        sent_command.additional_properties = d
        return sent_command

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

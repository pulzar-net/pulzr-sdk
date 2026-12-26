from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.adapter_command_result import (
    AdapterCommandResult,
    check_adapter_command_result,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adapter_command_params import AdapterCommandParams
    from ..models.adapter_command_response_type_0 import AdapterCommandResponseType0


T = TypeVar("T", bound="AdapterCommand")


@_attrs_define
class AdapterCommand:
    """
    Attributes:
        id (int | Unset):
        command_id (str | Unset):
        params (AdapterCommandParams | Unset):
        result (AdapterCommandResult | Unset):
        reason (None | str | Unset):
        response (AdapterCommandResponseType0 | None | Unset):
        sent_at (datetime.datetime | Unset):
        delivered_at (datetime.datetime | None | Unset):
        answered_at (datetime.datetime | None | Unset):
        expires_at (datetime.datetime | None | Unset):
        sent_by (None | str | Unset):
    """

    id: int | Unset = UNSET
    command_id: str | Unset = UNSET
    params: AdapterCommandParams | Unset = UNSET
    result: AdapterCommandResult | Unset = UNSET
    reason: None | str | Unset = UNSET
    response: AdapterCommandResponseType0 | None | Unset = UNSET
    sent_at: datetime.datetime | Unset = UNSET
    delivered_at: datetime.datetime | None | Unset = UNSET
    answered_at: datetime.datetime | None | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    sent_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.adapter_command_response_type_0 import AdapterCommandResponseType0  # noqa: PLC0415

        id = self.id

        command_id = self.command_id

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        response: dict[str, Any] | None | Unset
        if isinstance(self.response, Unset):
            response = UNSET
        elif isinstance(self.response, AdapterCommandResponseType0):
            response = self.response.to_dict()
        else:
            response = self.response

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        answered_at: None | str | Unset
        if isinstance(self.answered_at, Unset):
            answered_at = UNSET
        elif isinstance(self.answered_at, datetime.datetime):
            answered_at = self.answered_at.isoformat()
        else:
            answered_at = self.answered_at

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        sent_by: None | str | Unset
        if isinstance(self.sent_by, Unset):
            sent_by = UNSET
        else:
            sent_by = self.sent_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if command_id is not UNSET:
            field_dict["commandId"] = command_id
        if params is not UNSET:
            field_dict["params"] = params
        if result is not UNSET:
            field_dict["result"] = result
        if reason is not UNSET:
            field_dict["reason"] = reason
        if response is not UNSET:
            field_dict["response"] = response
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at
        if answered_at is not UNSET:
            field_dict["answeredAt"] = answered_at
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if sent_by is not UNSET:
            field_dict["sentBy"] = sent_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.adapter_command_params import AdapterCommandParams  # noqa: PLC0415
        from ..models.adapter_command_response_type_0 import AdapterCommandResponseType0  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        command_id = d.pop("commandId", UNSET)

        _params = d.pop("params", UNSET)
        params: AdapterCommandParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = AdapterCommandParams.from_dict(_params)

        _result = d.pop("result", UNSET)
        result: AdapterCommandResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = check_adapter_command_result(_result)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_response(data: object) -> AdapterCommandResponseType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_type_0 = AdapterCommandResponseType0.from_dict(data)

                return response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AdapterCommandResponseType0 | None | Unset, data)

        response = _parse_response(d.pop("response", UNSET))

        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at, Unset):
            sent_at = UNSET
        else:
            sent_at = datetime.datetime.fromisoformat(_sent_at)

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

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        def _parse_sent_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sent_by = _parse_sent_by(d.pop("sentBy", UNSET))

        adapter_command = cls(
            id=id,
            command_id=command_id,
            params=params,
            result=result,
            reason=reason,
            response=response,
            sent_at=sent_at,
            delivered_at=delivered_at,
            answered_at=answered_at,
            expires_at=expires_at,
            sent_by=sent_by,
        )

        adapter_command.additional_properties = d
        return adapter_command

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

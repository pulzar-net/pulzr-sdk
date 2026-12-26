from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageValueDirectCostAiByUserItem")


@_attrs_define
class UsageValueDirectCostAiByUserItem:
    """
    Attributes:
        user (str | Unset):
        sub (None | str | Unset):
        email (None | str | Unset):
        agent_tokens (int | Unset):
        call_tokens (int | Unset):
        amount (str | Unset):
        partly_unpriced (bool | Unset):
    """

    user: str | Unset = UNSET
    sub: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    agent_tokens: int | Unset = UNSET
    call_tokens: int | Unset = UNSET
    amount: str | Unset = UNSET
    partly_unpriced: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user = self.user

        sub: None | str | Unset
        if isinstance(self.sub, Unset):
            sub = UNSET
        else:
            sub = self.sub

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        agent_tokens = self.agent_tokens

        call_tokens = self.call_tokens

        amount = self.amount

        partly_unpriced = self.partly_unpriced

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if user is not UNSET:
            field_dict["user"] = user
        if sub is not UNSET:
            field_dict["sub"] = sub
        if email is not UNSET:
            field_dict["email"] = email
        if agent_tokens is not UNSET:
            field_dict["agentTokens"] = agent_tokens
        if call_tokens is not UNSET:
            field_dict["callTokens"] = call_tokens
        if amount is not UNSET:
            field_dict["amount"] = amount
        if partly_unpriced is not UNSET:
            field_dict["partlyUnpriced"] = partly_unpriced

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user = d.pop("user", UNSET)

        def _parse_sub(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub = _parse_sub(d.pop("sub", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        agent_tokens = d.pop("agentTokens", UNSET)

        call_tokens = d.pop("callTokens", UNSET)

        amount = d.pop("amount", UNSET)

        partly_unpriced = d.pop("partlyUnpriced", UNSET)

        usage_value_direct_cost_ai_by_user_item = cls(
            user=user,
            sub=sub,
            email=email,
            agent_tokens=agent_tokens,
            call_tokens=call_tokens,
            amount=amount,
            partly_unpriced=partly_unpriced,
        )

        usage_value_direct_cost_ai_by_user_item.additional_properties = d
        return usage_value_direct_cost_ai_by_user_item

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

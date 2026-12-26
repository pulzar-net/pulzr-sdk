from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.command_request_params import CommandRequestParams


T = TypeVar("T", bound="CommandRequest")


@_attrs_define
class CommandRequest:
    """
    Attributes:
        params (CommandRequestParams | Unset): Argument per parameter name.
        confirmed (bool | Unset): LoRaWAN only. Default the command's own.
        actor (str | Unset): From a platform or an API key only. Who or what it acts for, recorded as `sentBy` "<actor>
            via <the platform or the key owner's email>".
    """

    params: CommandRequestParams | Unset = UNSET
    confirmed: bool | Unset = UNSET
    actor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        confirmed = self.confirmed

        actor = self.actor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if params is not UNSET:
            field_dict["params"] = params
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed
        if actor is not UNSET:
            field_dict["actor"] = actor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.command_request_params import CommandRequestParams  # noqa: PLC0415

        d = dict(src_dict)
        _params = d.pop("params", UNSET)
        params: CommandRequestParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = CommandRequestParams.from_dict(_params)

        confirmed = d.pop("confirmed", UNSET)

        actor = d.pop("actor", UNSET)

        command_request = cls(
            params=params,
            confirmed=confirmed,
            actor=actor,
        )

        command_request.additional_properties = d
        return command_request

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

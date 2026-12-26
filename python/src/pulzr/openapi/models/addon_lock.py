from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AddonLock")


@_attrs_define
class AddonLock:
    """
    Attributes:
        deny (list[str]):
        reason (None | str):
        sent_to_gateway (bool):
    """

    deny: list[str]
    reason: None | str
    sent_to_gateway: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deny = self.deny

        reason: None | str
        reason = self.reason

        sent_to_gateway = self.sent_to_gateway

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deny": deny,
                "reason": reason,
                "sentToGateway": sent_to_gateway,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deny = cast(list[str], d.pop("deny"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        sent_to_gateway = d.pop("sentToGateway")

        addon_lock = cls(
            deny=deny,
            reason=reason,
            sent_to_gateway=sent_to_gateway,
        )

        addon_lock.additional_properties = d
        return addon_lock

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

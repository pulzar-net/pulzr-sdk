from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.internet_usage_kinds import InternetUsageKinds


T = TypeVar("T", bound="InternetUsageGateway")


@_attrs_define
class InternetUsageGateway:
    """
    Attributes:
        gateway_id (str | Unset):
        name (None | str | Unset):
        by_kind (InternetUsageKinds | Unset):
        internet_bytes (int | Unset):
    """

    gateway_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    by_kind: InternetUsageKinds | Unset = UNSET
    internet_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        by_kind: dict[str, Any] | Unset = UNSET
        if not isinstance(self.by_kind, Unset):
            by_kind = self.by_kind.to_dict()

        internet_bytes = self.internet_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if name is not UNSET:
            field_dict["name"] = name
        if by_kind is not UNSET:
            field_dict["byKind"] = by_kind
        if internet_bytes is not UNSET:
            field_dict["internetBytes"] = internet_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.internet_usage_kinds import InternetUsageKinds  # noqa: PLC0415

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        _by_kind = d.pop("byKind", UNSET)
        by_kind: InternetUsageKinds | Unset
        if isinstance(_by_kind, Unset):
            by_kind = UNSET
        else:
            by_kind = InternetUsageKinds.from_dict(_by_kind)

        internet_bytes = d.pop("internetBytes", UNSET)

        internet_usage_gateway = cls(
            gateway_id=gateway_id,
            name=name,
            by_kind=by_kind,
            internet_bytes=internet_bytes,
        )

        internet_usage_gateway.additional_properties = d
        return internet_usage_gateway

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

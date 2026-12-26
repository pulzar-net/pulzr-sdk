from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_webhook_deliveries_query_status import (
    ListWebhookDeliveriesQueryStatus,
    check_list_webhook_deliveries_query_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListWebhookDeliveriesQuery")


@_attrs_define
class ListWebhookDeliveriesQuery:
    """
    Attributes:
        status (ListWebhookDeliveriesQueryStatus | Unset):
        limit (int | Unset):  Default: 50.
    """

    status: ListWebhookDeliveriesQueryStatus | Unset = UNSET
    limit: int | Unset = 50
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ListWebhookDeliveriesQueryStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_list_webhook_deliveries_query_status(_status)

        limit = d.pop("limit", UNSET)

        list_webhook_deliveries_query = cls(
            status=status,
            limit=limit,
        )

        list_webhook_deliveries_query.additional_properties = d
        return list_webhook_deliveries_query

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

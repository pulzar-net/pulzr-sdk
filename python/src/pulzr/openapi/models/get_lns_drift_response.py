from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_lns_drift_response_counts import GetLnsDriftResponseCounts
    from ..models.get_lns_drift_response_drift_item import GetLnsDriftResponseDriftItem


T = TypeVar("T", bound="GetLnsDriftResponse")


@_attrs_define
class GetLnsDriftResponse:
    """
    Attributes:
        checked_at (datetime.datetime):
        ok (bool): No drift.
        counts (GetLnsDriftResponseCounts): What was compared (`orgs`, `tenants`, `deviceTypes`, `devices`).
        drift (list[GetLnsDriftResponseDriftItem]):
    """

    checked_at: datetime.datetime
    ok: bool
    counts: GetLnsDriftResponseCounts
    drift: list[GetLnsDriftResponseDriftItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checked_at = self.checked_at.isoformat()

        ok = self.ok

        counts = self.counts.to_dict()

        drift = []
        for drift_item_data in self.drift:
            drift_item = drift_item_data.to_dict()
            drift.append(drift_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checkedAt": checked_at,
                "ok": ok,
                "counts": counts,
                "drift": drift,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_lns_drift_response_counts import GetLnsDriftResponseCounts  # noqa: PLC0415
        from ..models.get_lns_drift_response_drift_item import (
            GetLnsDriftResponseDriftItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        checked_at = datetime.datetime.fromisoformat(d.pop("checkedAt"))

        ok = d.pop("ok")

        counts = GetLnsDriftResponseCounts.from_dict(d.pop("counts"))

        drift = []
        _drift = d.pop("drift")
        for drift_item_data in _drift:
            drift_item = GetLnsDriftResponseDriftItem.from_dict(drift_item_data)

            drift.append(drift_item)

        get_lns_drift_response = cls(
            checked_at=checked_at,
            ok=ok,
            counts=counts,
            drift=drift,
        )

        get_lns_drift_response.additional_properties = d
        return get_lns_drift_response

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

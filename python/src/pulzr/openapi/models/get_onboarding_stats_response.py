from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetOnboardingStatsResponse")


@_attrs_define
class GetOnboardingStatsResponse:
    """
    Attributes:
        median_seconds (float | None):
        p_90_seconds (float | None):
        count (int):
    """

    median_seconds: float | None
    p_90_seconds: float | None
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        median_seconds: float | None
        median_seconds = self.median_seconds

        p_90_seconds: float | None
        p_90_seconds = self.p_90_seconds

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "medianSeconds": median_seconds,
                "p90Seconds": p_90_seconds,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_median_seconds(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        median_seconds = _parse_median_seconds(d.pop("medianSeconds"))

        def _parse_p_90_seconds(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        p_90_seconds = _parse_p_90_seconds(d.pop("p90Seconds"))

        count = d.pop("count")

        get_onboarding_stats_response = cls(
            median_seconds=median_seconds,
            p_90_seconds=p_90_seconds,
            count=count,
        )

        get_onboarding_stats_response.additional_properties = d
        return get_onboarding_stats_response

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

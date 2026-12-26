from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.onboarding_source_metrics import OnboardingSourceMetrics


T = TypeVar("T", bound="BySource")


@_attrs_define
class BySource:
    """
    Attributes:
        catalog (OnboardingSourceMetrics):
        generated (OnboardingSourceMetrics):
    """

    catalog: OnboardingSourceMetrics
    generated: OnboardingSourceMetrics
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        catalog = self.catalog.to_dict()

        generated = self.generated.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "catalog": catalog,
                "generated": generated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_source_metrics import OnboardingSourceMetrics  # noqa: PLC0415

        d = dict(src_dict)
        catalog = OnboardingSourceMetrics.from_dict(d.pop("catalog"))

        generated = OnboardingSourceMetrics.from_dict(d.pop("generated"))

        by_source = cls(
            catalog=catalog,
            generated=generated,
        )

        by_source.additional_properties = d
        return by_source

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

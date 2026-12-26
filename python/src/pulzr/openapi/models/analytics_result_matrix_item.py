from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnalyticsResultMatrixItem")


@_attrs_define
class AnalyticsResultMatrixItem:
    """
    Attributes:
        dow (int): ISO day of week; 1 is Monday.
        hour (int):
        value (float):
        samples (int):
    """

    dow: int
    hour: int
    value: float
    samples: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dow = self.dow

        hour = self.hour

        value = self.value

        samples = self.samples

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dow": dow,
                "hour": hour,
                "value": value,
                "samples": samples,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dow = d.pop("dow")

        hour = d.pop("hour")

        value = d.pop("value")

        samples = d.pop("samples")

        analytics_result_matrix_item = cls(
            dow=dow,
            hour=hour,
            value=value,
            samples=samples,
        )

        analytics_result_matrix_item.additional_properties = d
        return analytics_result_matrix_item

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

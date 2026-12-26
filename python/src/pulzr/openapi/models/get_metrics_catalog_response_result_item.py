from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_metrics_catalog_response_result_item_type import (
    GetMetricsCatalogResponseResultItemType,
    check_get_metrics_catalog_response_result_item_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetMetricsCatalogResponseResultItem")


@_attrs_define
class GetMetricsCatalogResponseResultItem:
    """
    Attributes:
        name (str):
        kind (str):
        type_ (GetMetricsCatalogResponseResultItemType):
        unit (str):
        description (str):
        rate_unit (None | str | Unset):
        source (str | Unset):
    """

    name: str
    kind: str
    type_: GetMetricsCatalogResponseResultItemType
    unit: str
    description: str
    rate_unit: None | str | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        kind = self.kind

        type_: str = self.type_

        unit = self.unit

        description = self.description

        rate_unit: None | str | Unset
        if isinstance(self.rate_unit, Unset):
            rate_unit = UNSET
        else:
            rate_unit = self.rate_unit

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "kind": kind,
                "type": type_,
                "unit": unit,
                "description": description,
            }
        )
        if rate_unit is not UNSET:
            field_dict["rateUnit"] = rate_unit
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        kind = d.pop("kind")

        type_ = check_get_metrics_catalog_response_result_item_type(d.pop("type"))

        unit = d.pop("unit")

        description = d.pop("description")

        def _parse_rate_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_unit = _parse_rate_unit(d.pop("rateUnit", UNSET))

        source = d.pop("source", UNSET)

        get_metrics_catalog_response_result_item = cls(
            name=name,
            kind=kind,
            type_=type_,
            unit=unit,
            description=description,
            rate_unit=rate_unit,
            source=source,
        )

        get_metrics_catalog_response_result_item.additional_properties = d
        return get_metrics_catalog_response_result_item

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

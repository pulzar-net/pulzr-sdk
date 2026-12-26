from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_spec import DashboardSpec


T = TypeVar("T", bound="ListDeviceTypeDashboardsResponseResultItem")


@_attrs_define
class ListDeviceTypeDashboardsResponseResultItem:
    """
    Attributes:
        name (str | Unset):
        title (str | Unset):
        spec (DashboardSpec | Unset): A dashboard document. The full schema is `GET /api/v1/dashboards/schema`.
    """

    name: str | Unset = UNSET
    title: str | Unset = UNSET
    spec: DashboardSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        title = self.title

        spec: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spec, Unset):
            spec = self.spec.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if title is not UNSET:
            field_dict["title"] = title
        if spec is not UNSET:
            field_dict["spec"] = spec

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_spec import DashboardSpec  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        title = d.pop("title", UNSET)

        _spec = d.pop("spec", UNSET)
        spec: DashboardSpec | Unset
        if isinstance(_spec, Unset):
            spec = UNSET
        else:
            spec = DashboardSpec.from_dict(_spec)

        list_device_type_dashboards_response_result_item = cls(
            name=name,
            title=title,
            spec=spec,
        )

        list_device_type_dashboards_response_result_item.additional_properties = d
        return list_device_type_dashboards_response_result_item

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

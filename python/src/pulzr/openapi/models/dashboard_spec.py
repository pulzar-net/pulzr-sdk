from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_spec_panels_item import DashboardSpecPanelsItem
    from ..models.dashboard_spec_time_range import DashboardSpecTimeRange
    from ..models.dashboard_spec_variables_item import DashboardSpecVariablesItem


T = TypeVar("T", bound="DashboardSpec")


@_attrs_define
class DashboardSpec:
    """A dashboard document. The full schema is `GET /api/v1/dashboards/schema`.

    Attributes:
        version (Literal[1]):
        title (str):
        panels (list[DashboardSpecPanelsItem]):
        description (str | Unset):
        time_range (DashboardSpecTimeRange | Unset):
        refresh_seconds (int | Unset):
        variables (list[DashboardSpecVariablesItem] | Unset):
    """

    version: Literal[1]
    title: str
    panels: list[DashboardSpecPanelsItem]
    description: str | Unset = UNSET
    time_range: DashboardSpecTimeRange | Unset = UNSET
    refresh_seconds: int | Unset = UNSET
    variables: list[DashboardSpecVariablesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        title = self.title

        panels = []
        for panels_item_data in self.panels:
            panels_item = panels_item_data.to_dict()
            panels.append(panels_item)

        description = self.description

        time_range: dict[str, Any] | Unset = UNSET
        if not isinstance(self.time_range, Unset):
            time_range = self.time_range.to_dict()

        refresh_seconds = self.refresh_seconds

        variables: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = []
            for variables_item_data in self.variables:
                variables_item = variables_item_data.to_dict()
                variables.append(variables_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "title": title,
                "panels": panels,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if time_range is not UNSET:
            field_dict["timeRange"] = time_range
        if refresh_seconds is not UNSET:
            field_dict["refreshSeconds"] = refresh_seconds
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_spec_panels_item import DashboardSpecPanelsItem  # noqa: PLC0415
        from ..models.dashboard_spec_time_range import DashboardSpecTimeRange  # noqa: PLC0415
        from ..models.dashboard_spec_variables_item import DashboardSpecVariablesItem  # noqa: PLC0415

        d = dict(src_dict)
        version = cast(Literal[1], d.pop("version"))
        if version != 1:
            raise ValueError(f"version must match const 1, got '{version}'")

        title = d.pop("title")

        panels = []
        _panels = d.pop("panels")
        for panels_item_data in _panels:
            panels_item = DashboardSpecPanelsItem.from_dict(panels_item_data)

            panels.append(panels_item)

        description = d.pop("description", UNSET)

        _time_range = d.pop("timeRange", UNSET)
        time_range: DashboardSpecTimeRange | Unset
        if isinstance(_time_range, Unset):
            time_range = UNSET
        else:
            time_range = DashboardSpecTimeRange.from_dict(_time_range)

        refresh_seconds = d.pop("refreshSeconds", UNSET)

        _variables = d.pop("variables", UNSET)
        variables: list[DashboardSpecVariablesItem] | Unset = UNSET
        if _variables is not UNSET:
            variables = []
            for variables_item_data in _variables:
                variables_item = DashboardSpecVariablesItem.from_dict(
                    variables_item_data
                )

                variables.append(variables_item)

        dashboard_spec = cls(
            version=version,
            title=title,
            panels=panels,
            description=description,
            time_range=time_range,
            refresh_seconds=refresh_seconds,
            variables=variables,
        )

        dashboard_spec.additional_properties = d
        return dashboard_spec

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

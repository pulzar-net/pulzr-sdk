from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PublishDevicePackageRequestDashboards")


@_attrs_define
class PublishDevicePackageRequestDashboards:
    """The package's dashboards/<name>.json, by name, as text: lowercase letters, digits, - and _, at most 20. Each is
    checked against the dashboard schema, and one that fails refuses the publish. Outside the hash: they replace the
    revision's, including on a revision already kept. Absent, a kept revision keeps its own and a new one takes the
    deployed revision's.

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        publish_device_package_request_dashboards = cls()

        publish_device_package_request_dashboards.additional_properties = d
        return publish_device_package_request_dashboards

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

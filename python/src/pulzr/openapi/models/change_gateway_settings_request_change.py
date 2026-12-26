from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.change_gateway_settings_request_change_patch import (
        ChangeGatewaySettingsRequestChangePatch,
    )


T = TypeVar("T", bound="ChangeGatewaySettingsRequestChange")


@_attrs_define
class ChangeGatewaySettingsRequestChange:
    """
    Attributes:
        area (str):
        patch (ChangeGatewaySettingsRequestChangePatch):
    """

    area: str
    patch: ChangeGatewaySettingsRequestChangePatch
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        area = self.area

        patch = self.patch.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "area": area,
                "patch": patch,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.change_gateway_settings_request_change_patch import (
            ChangeGatewaySettingsRequestChangePatch,  # noqa: PLC0415
        )

        d = dict(src_dict)
        area = d.pop("area")

        patch = ChangeGatewaySettingsRequestChangePatch.from_dict(d.pop("patch"))

        change_gateway_settings_request_change = cls(
            area=area,
            patch=patch,
        )

        change_gateway_settings_request_change.additional_properties = d
        return change_gateway_settings_request_change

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

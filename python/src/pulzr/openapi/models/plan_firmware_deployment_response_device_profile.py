from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanFirmwareDeploymentResponseDeviceProfile")


@_attrs_define
class PlanFirmwareDeploymentResponseDeviceProfile:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset): The profile's stored name in the LNS.
        region (str | Unset):
        device_type_name (None | str | Unset): "Vendor Model" of the type deployed to the profile; null where none is.
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    region: str | Unset = UNSET
    device_type_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        region = self.region

        device_type_name: None | str | Unset
        if isinstance(self.device_type_name, Unset):
            device_type_name = UNSET
        else:
            device_type_name = self.device_type_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if region is not UNSET:
            field_dict["region"] = region
        if device_type_name is not UNSET:
            field_dict["deviceTypeName"] = device_type_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        region = d.pop("region", UNSET)

        def _parse_device_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_name = _parse_device_type_name(d.pop("deviceTypeName", UNSET))

        plan_firmware_deployment_response_device_profile = cls(
            id=id,
            name=name,
            region=region,
            device_type_name=device_type_name,
        )

        plan_firmware_deployment_response_device_profile.additional_properties = d
        return plan_firmware_deployment_response_device_profile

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_ip_device_settings_response_schema import (
        GetIpDeviceSettingsResponseSchema,
    )
    from ..models.get_ip_device_settings_response_values import (
        GetIpDeviceSettingsResponseValues,
    )


T = TypeVar("T", bound="GetIpDeviceSettingsResponse")


@_attrs_define
class GetIpDeviceSettingsResponse:
    """
    Attributes:
        values (GetIpDeviceSettingsResponseValues | Unset):
        reported_at (datetime.datetime | None | Unset):
        version (int | None | Unset):
        by (None | str | Unset): `local`, or the request that last changed them.
        schema (GetIpDeviceSettingsResponseSchema | Unset):
        editable (list[str] | Unset):
    """

    values: GetIpDeviceSettingsResponseValues | Unset = UNSET
    reported_at: datetime.datetime | None | Unset = UNSET
    version: int | None | Unset = UNSET
    by: None | str | Unset = UNSET
    schema: GetIpDeviceSettingsResponseSchema | Unset = UNSET
    editable: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        reported_at: None | str | Unset
        if isinstance(self.reported_at, Unset):
            reported_at = UNSET
        elif isinstance(self.reported_at, datetime.datetime):
            reported_at = self.reported_at.isoformat()
        else:
            reported_at = self.reported_at

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        by: None | str | Unset
        if isinstance(self.by, Unset):
            by = UNSET
        else:
            by = self.by

        schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schema, Unset):
            schema = self.schema.to_dict()

        editable: list[str] | Unset = UNSET
        if not isinstance(self.editable, Unset):
            editable = self.editable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if values is not UNSET:
            field_dict["values"] = values
        if reported_at is not UNSET:
            field_dict["reportedAt"] = reported_at
        if version is not UNSET:
            field_dict["version"] = version
        if by is not UNSET:
            field_dict["by"] = by
        if schema is not UNSET:
            field_dict["schema"] = schema
        if editable is not UNSET:
            field_dict["editable"] = editable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_ip_device_settings_response_schema import (
            GetIpDeviceSettingsResponseSchema,  # noqa: PLC0415
        )
        from ..models.get_ip_device_settings_response_values import (
            GetIpDeviceSettingsResponseValues,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _values = d.pop("values", UNSET)
        values: GetIpDeviceSettingsResponseValues | Unset
        if isinstance(_values, Unset):
            values = UNSET
        else:
            values = GetIpDeviceSettingsResponseValues.from_dict(_values)

        def _parse_reported_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reported_at_type_0 = datetime.datetime.fromisoformat(data)

                return reported_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        reported_at = _parse_reported_at(d.pop("reportedAt", UNSET))

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        def _parse_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        by = _parse_by(d.pop("by", UNSET))

        _schema = d.pop("schema", UNSET)
        schema: GetIpDeviceSettingsResponseSchema | Unset
        if isinstance(_schema, Unset):
            schema = UNSET
        else:
            schema = GetIpDeviceSettingsResponseSchema.from_dict(_schema)

        editable = cast(list[str], d.pop("editable", UNSET))

        get_ip_device_settings_response = cls(
            values=values,
            reported_at=reported_at,
            version=version,
            by=by,
            schema=schema,
            editable=editable,
        )

        get_ip_device_settings_response.additional_properties = d
        return get_ip_device_settings_response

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

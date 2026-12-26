from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_gateway_settings_response_area_cls import (
    GetGatewaySettingsResponseAreaCls,
    check_get_gateway_settings_response_area_cls,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_gateway_settings_response_area_reported_type_0 import (
        GetGatewaySettingsResponseAreaReportedType0,
    )
    from ..models.get_gateway_settings_response_area_schema import (
        GetGatewaySettingsResponseAreaSchema,
    )


T = TypeVar("T", bound="GetGatewaySettingsResponseArea")


@_attrs_define
class GetGatewaySettingsResponseArea:
    """
    Attributes:
        id (str | Unset):
        title (str | Unset):
        group (str | Unset):
        cls (GetGatewaySettingsResponseAreaCls | Unset):
        schema (GetGatewaySettingsResponseAreaSchema | Unset):
        reported (GetGatewaySettingsResponseAreaReportedType0 | None | Unset):
        reported_at (None | str | Unset):
        source (None | str | Unset):
        editable (bool | Unset):
        bytes_ (int | Unset):
    """

    id: str | Unset = UNSET
    title: str | Unset = UNSET
    group: str | Unset = UNSET
    cls: GetGatewaySettingsResponseAreaCls | Unset = UNSET
    schema: GetGatewaySettingsResponseAreaSchema | Unset = UNSET
    reported: GetGatewaySettingsResponseAreaReportedType0 | None | Unset = UNSET
    reported_at: None | str | Unset = UNSET
    source: None | str | Unset = UNSET
    editable: bool | Unset = UNSET
    bytes_: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_gateway_settings_response_area_reported_type_0 import (
            GetGatewaySettingsResponseAreaReportedType0,  # noqa: PLC0415
        )

        id = self.id

        title = self.title

        group = self.group

        cls: str | Unset = UNSET
        if not isinstance(self.cls, Unset):
            cls = self.cls

        schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schema, Unset):
            schema = self.schema.to_dict()

        reported: dict[str, Any] | None | Unset
        if isinstance(self.reported, Unset):
            reported = UNSET
        elif isinstance(self.reported, GetGatewaySettingsResponseAreaReportedType0):
            reported = self.reported.to_dict()
        else:
            reported = self.reported

        reported_at: None | str | Unset
        if isinstance(self.reported_at, Unset):
            reported_at = UNSET
        else:
            reported_at = self.reported_at

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        editable = self.editable

        bytes_ = self.bytes_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if group is not UNSET:
            field_dict["group"] = group
        if cls is not UNSET:
            field_dict["cls"] = cls
        if schema is not UNSET:
            field_dict["schema"] = schema
        if reported is not UNSET:
            field_dict["reported"] = reported
        if reported_at is not UNSET:
            field_dict["reportedAt"] = reported_at
        if source is not UNSET:
            field_dict["source"] = source
        if editable is not UNSET:
            field_dict["editable"] = editable
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_settings_response_area_reported_type_0 import (
            GetGatewaySettingsResponseAreaReportedType0,  # noqa: PLC0415
        )
        from ..models.get_gateway_settings_response_area_schema import (
            GetGatewaySettingsResponseAreaSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        title = d.pop("title", UNSET)

        group = d.pop("group", UNSET)

        _cls = d.pop("cls", UNSET)
        cls: GetGatewaySettingsResponseAreaCls | Unset
        if isinstance(_cls, Unset):
            cls = UNSET
        else:
            cls = check_get_gateway_settings_response_area_cls(_cls)

        _schema = d.pop("schema", UNSET)
        schema: GetGatewaySettingsResponseAreaSchema | Unset
        if isinstance(_schema, Unset):
            schema = UNSET
        else:
            schema = GetGatewaySettingsResponseAreaSchema.from_dict(_schema)

        def _parse_reported(
            data: object,
        ) -> GetGatewaySettingsResponseAreaReportedType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reported_type_0 = GetGatewaySettingsResponseAreaReportedType0.from_dict(
                    data
                )

                return reported_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetGatewaySettingsResponseAreaReportedType0 | None | Unset, data
            )

        reported = _parse_reported(d.pop("reported", UNSET))

        def _parse_reported_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reported_at = _parse_reported_at(d.pop("reportedAt", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        editable = d.pop("editable", UNSET)

        bytes_ = d.pop("bytes", UNSET)

        get_gateway_settings_response_area = cls(
            id=id,
            title=title,
            group=group,
            cls=cls,
            schema=schema,
            reported=reported,
            reported_at=reported_at,
            source=source,
            editable=editable,
            bytes_=bytes_,
        )

        get_gateway_settings_response_area.additional_properties = d
        return get_gateway_settings_response_area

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

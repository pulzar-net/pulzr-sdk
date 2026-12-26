from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_config_paths_item import (
    DeviceConfigPathsItem,
    check_device_config_paths_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_config_config_type_0 import DeviceConfigConfigType0
    from ..models.device_config_reported_type_0 import DeviceConfigReportedType0
    from ..models.device_config_schema_type_0 import DeviceConfigSchemaType0


T = TypeVar("T", bound="DeviceConfig")


@_attrs_define
class DeviceConfig:
    """
    Attributes:
        dev_eui (str):
        config (DeviceConfigConfigType0 | None): Null when nothing was ever written.
        version (int): 0 when nothing was ever written.
        updated_at (datetime.datetime | None):
        updated_by (None | str):
        schema (DeviceConfigSchemaType0 | None): The device type's config JSON Schema.
        reported (DeviceConfigReportedType0 | None): What the device last said it is set to.
        reported_at (datetime.datetime | None):
        applied_version (int | None): The last `version` delivered over the air.
        applied_at (datetime.datetime | None):
        over_the_air (bool): Whether the network can deliver it, rather than someone at the device.
        device_type_id (None | str | Unset): The entry in /provisioning/config-schemas this device is configured by.
        paths (list[DeviceConfigPathsItem] | Unset): The ways it can be delivered now, preferred first; what `via` may
            name on apply. Both for a LoRaWAN device with a MAC whose type can take settings either way.
    """

    dev_eui: str
    config: DeviceConfigConfigType0 | None
    version: int
    updated_at: datetime.datetime | None
    updated_by: None | str
    schema: DeviceConfigSchemaType0 | None
    reported: DeviceConfigReportedType0 | None
    reported_at: datetime.datetime | None
    applied_version: int | None
    applied_at: datetime.datetime | None
    over_the_air: bool
    device_type_id: None | str | Unset = UNSET
    paths: list[DeviceConfigPathsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_config_config_type_0 import DeviceConfigConfigType0  # noqa: PLC0415
        from ..models.device_config_reported_type_0 import DeviceConfigReportedType0  # noqa: PLC0415
        from ..models.device_config_schema_type_0 import DeviceConfigSchemaType0  # noqa: PLC0415

        dev_eui = self.dev_eui

        config: dict[str, Any] | None
        if isinstance(self.config, DeviceConfigConfigType0):
            config = self.config.to_dict()
        else:
            config = self.config

        version = self.version

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        updated_by: None | str
        updated_by = self.updated_by

        schema: dict[str, Any] | None
        if isinstance(self.schema, DeviceConfigSchemaType0):
            schema = self.schema.to_dict()
        else:
            schema = self.schema

        reported: dict[str, Any] | None
        if isinstance(self.reported, DeviceConfigReportedType0):
            reported = self.reported.to_dict()
        else:
            reported = self.reported

        reported_at: None | str
        if isinstance(self.reported_at, datetime.datetime):
            reported_at = self.reported_at.isoformat()
        else:
            reported_at = self.reported_at

        applied_version: int | None
        applied_version = self.applied_version

        applied_at: None | str
        if isinstance(self.applied_at, datetime.datetime):
            applied_at = self.applied_at.isoformat()
        else:
            applied_at = self.applied_at

        over_the_air = self.over_the_air

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        paths: list[str] | Unset = UNSET
        if not isinstance(self.paths, Unset):
            paths = []
            for paths_item_data in self.paths:
                paths_item: str = paths_item_data
                paths.append(paths_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "config": config,
                "version": version,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
                "schema": schema,
                "reported": reported,
                "reportedAt": reported_at,
                "appliedVersion": applied_version,
                "appliedAt": applied_at,
                "overTheAir": over_the_air,
            }
        )
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if paths is not UNSET:
            field_dict["paths"] = paths

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_config_config_type_0 import DeviceConfigConfigType0  # noqa: PLC0415
        from ..models.device_config_reported_type_0 import DeviceConfigReportedType0  # noqa: PLC0415
        from ..models.device_config_schema_type_0 import DeviceConfigSchemaType0  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_config(data: object) -> DeviceConfigConfigType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = DeviceConfigConfigType0.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceConfigConfigType0 | None, data)

        config = _parse_config(d.pop("config"))

        version = d.pop("version")

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        def _parse_updated_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_by = _parse_updated_by(d.pop("updatedBy"))

        def _parse_schema(data: object) -> DeviceConfigSchemaType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schema_type_0 = DeviceConfigSchemaType0.from_dict(data)

                return schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceConfigSchemaType0 | None, data)

        schema = _parse_schema(d.pop("schema"))

        def _parse_reported(data: object) -> DeviceConfigReportedType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reported_type_0 = DeviceConfigReportedType0.from_dict(data)

                return reported_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceConfigReportedType0 | None, data)

        reported = _parse_reported(d.pop("reported"))

        def _parse_reported_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reported_at_type_0 = datetime.datetime.fromisoformat(data)

                return reported_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        reported_at = _parse_reported_at(d.pop("reportedAt"))

        def _parse_applied_version(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        applied_version = _parse_applied_version(d.pop("appliedVersion"))

        def _parse_applied_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applied_at_type_0 = datetime.datetime.fromisoformat(data)

                return applied_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        applied_at = _parse_applied_at(d.pop("appliedAt"))

        over_the_air = d.pop("overTheAir")

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        _paths = d.pop("paths", UNSET)
        paths: list[DeviceConfigPathsItem] | Unset = UNSET
        if _paths is not UNSET:
            paths = []
            for paths_item_data in _paths:
                paths_item = check_device_config_paths_item(paths_item_data)

                paths.append(paths_item)

        device_config = cls(
            dev_eui=dev_eui,
            config=config,
            version=version,
            updated_at=updated_at,
            updated_by=updated_by,
            schema=schema,
            reported=reported,
            reported_at=reported_at,
            applied_version=applied_version,
            applied_at=applied_at,
            over_the_air=over_the_air,
            device_type_id=device_type_id,
            paths=paths,
        )

        device_config.additional_properties = d
        return device_config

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

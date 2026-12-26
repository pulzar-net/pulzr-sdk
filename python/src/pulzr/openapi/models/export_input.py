from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.export_input_granularity import (
    ExportInputGranularity,
    check_export_input_granularity,
)
from ..models.export_input_tables_item import (
    ExportInputTablesItem,
    check_export_input_tables_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.export_input_credentials import ExportInputCredentials


T = TypeVar("T", bound="ExportInput")


@_attrs_define
class ExportInput:
    """
    Attributes:
        name (str | Unset):
        tables (list[ExportInputTablesItem] | Unset):
        granularity (ExportInputGranularity | Unset):  Default: 'hour'.
        endpoint (None | str | Unset): Omit for AWS S3; the store's URL for R2, MinIO, GCS
            (https://storage.googleapis.com).
        region (None | str | Unset): Required for AWS S3; `auto` for R2.
        bucket (str | Unset):
        prefix (str | Unset):
        enabled (bool | Unset):
        credentials (ExportInputCredentials | Unset): Write-only. Required on create.
    """

    name: str | Unset = UNSET
    tables: list[ExportInputTablesItem] | Unset = UNSET
    granularity: ExportInputGranularity | Unset = "hour"
    endpoint: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    bucket: str | Unset = UNSET
    prefix: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    credentials: ExportInputCredentials | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        tables: list[str] | Unset = UNSET
        if not isinstance(self.tables, Unset):
            tables = []
            for tables_item_data in self.tables:
                tables_item: str = tables_item_data
                tables.append(tables_item)

        granularity: str | Unset = UNSET
        if not isinstance(self.granularity, Unset):
            granularity = self.granularity

        endpoint: None | str | Unset
        if isinstance(self.endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = self.endpoint

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        bucket = self.bucket

        prefix = self.prefix

        enabled = self.enabled

        credentials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credentials, Unset):
            credentials = self.credentials.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if tables is not UNSET:
            field_dict["tables"] = tables
        if granularity is not UNSET:
            field_dict["granularity"] = granularity
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if region is not UNSET:
            field_dict["region"] = region
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if credentials is not UNSET:
            field_dict["credentials"] = credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.export_input_credentials import ExportInputCredentials  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _tables = d.pop("tables", UNSET)
        tables: list[ExportInputTablesItem] | Unset = UNSET
        if _tables is not UNSET:
            tables = []
            for tables_item_data in _tables:
                tables_item = check_export_input_tables_item(tables_item_data)

                tables.append(tables_item)

        _granularity = d.pop("granularity", UNSET)
        granularity: ExportInputGranularity | Unset
        if isinstance(_granularity, Unset):
            granularity = UNSET
        else:
            granularity = check_export_input_granularity(_granularity)

        def _parse_endpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        endpoint = _parse_endpoint(d.pop("endpoint", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        bucket = d.pop("bucket", UNSET)

        prefix = d.pop("prefix", UNSET)

        enabled = d.pop("enabled", UNSET)

        _credentials = d.pop("credentials", UNSET)
        credentials: ExportInputCredentials | Unset
        if isinstance(_credentials, Unset):
            credentials = UNSET
        else:
            credentials = ExportInputCredentials.from_dict(_credentials)

        export_input = cls(
            name=name,
            tables=tables,
            granularity=granularity,
            endpoint=endpoint,
            region=region,
            bucket=bucket,
            prefix=prefix,
            enabled=enabled,
            credentials=credentials,
        )

        export_input.additional_properties = d
        return export_input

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

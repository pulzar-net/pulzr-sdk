from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.export_granularity import ExportGranularity, check_export_granularity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.export_backfill import ExportBackfill
    from ..models.export_partition import ExportPartition


T = TypeVar("T", bound="Export")


@_attrs_define
class Export:
    """
    Attributes:
        id (UUID):
        name (str):
        tables (list[str]):
        granularity (ExportGranularity):
        bucket (str):
        prefix (str):
        credentials_set (bool):
        enabled (bool):
        cursor (datetime.datetime): Everything before this has been exported.
        endpoint (None | str | Unset):
        region (None | str | Unset):
        backfill (ExportBackfill | None | Unset):
        last_run_at (datetime.datetime | None | Unset):
        last_success_at (datetime.datetime | None | Unset):
        last_error (None | str | Unset):
        consecutive_failures (int | Unset):
        created_by (None | str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        partitions (list[ExportPartition] | Unset): Most recent writes; on the single-export read only.
    """

    id: UUID
    name: str
    tables: list[str]
    granularity: ExportGranularity
    bucket: str
    prefix: str
    credentials_set: bool
    enabled: bool
    cursor: datetime.datetime
    endpoint: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    backfill: ExportBackfill | None | Unset = UNSET
    last_run_at: datetime.datetime | None | Unset = UNSET
    last_success_at: datetime.datetime | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    consecutive_failures: int | Unset = UNSET
    created_by: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    partitions: list[ExportPartition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.export_backfill import ExportBackfill  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        tables = self.tables

        granularity: str = self.granularity

        bucket = self.bucket

        prefix = self.prefix

        credentials_set = self.credentials_set

        enabled = self.enabled

        cursor = self.cursor.isoformat()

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

        backfill: dict[str, Any] | None | Unset
        if isinstance(self.backfill, Unset):
            backfill = UNSET
        elif isinstance(self.backfill, ExportBackfill):
            backfill = self.backfill.to_dict()
        else:
            backfill = self.backfill

        last_run_at: None | str | Unset
        if isinstance(self.last_run_at, Unset):
            last_run_at = UNSET
        elif isinstance(self.last_run_at, datetime.datetime):
            last_run_at = self.last_run_at.isoformat()
        else:
            last_run_at = self.last_run_at

        last_success_at: None | str | Unset
        if isinstance(self.last_success_at, Unset):
            last_success_at = UNSET
        elif isinstance(self.last_success_at, datetime.datetime):
            last_success_at = self.last_success_at.isoformat()
        else:
            last_success_at = self.last_success_at

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        consecutive_failures = self.consecutive_failures

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        partitions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.partitions, Unset):
            partitions = []
            for partitions_item_data in self.partitions:
                partitions_item = partitions_item_data.to_dict()
                partitions.append(partitions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "tables": tables,
                "granularity": granularity,
                "bucket": bucket,
                "prefix": prefix,
                "credentialsSet": credentials_set,
                "enabled": enabled,
                "cursor": cursor,
            }
        )
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if region is not UNSET:
            field_dict["region"] = region
        if backfill is not UNSET:
            field_dict["backfill"] = backfill
        if last_run_at is not UNSET:
            field_dict["lastRunAt"] = last_run_at
        if last_success_at is not UNSET:
            field_dict["lastSuccessAt"] = last_success_at
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if consecutive_failures is not UNSET:
            field_dict["consecutiveFailures"] = consecutive_failures
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if partitions is not UNSET:
            field_dict["partitions"] = partitions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.export_backfill import ExportBackfill  # noqa: PLC0415
        from ..models.export_partition import ExportPartition  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        tables = cast(list[str], d.pop("tables"))

        granularity = check_export_granularity(d.pop("granularity"))

        bucket = d.pop("bucket")

        prefix = d.pop("prefix")

        credentials_set = d.pop("credentialsSet")

        enabled = d.pop("enabled")

        cursor = datetime.datetime.fromisoformat(d.pop("cursor"))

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

        def _parse_backfill(data: object) -> ExportBackfill | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backfill_type_0 = ExportBackfill.from_dict(data)

                return backfill_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExportBackfill | None | Unset, data)

        backfill = _parse_backfill(d.pop("backfill", UNSET))

        def _parse_last_run_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_run_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_run_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_run_at = _parse_last_run_at(d.pop("lastRunAt", UNSET))

        def _parse_last_success_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_success_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_success_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_success_at = _parse_last_success_at(d.pop("lastSuccessAt", UNSET))

        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))

        consecutive_failures = d.pop("consecutiveFailures", UNSET)

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        _partitions = d.pop("partitions", UNSET)
        partitions: list[ExportPartition] | Unset = UNSET
        if _partitions is not UNSET:
            partitions = []
            for partitions_item_data in _partitions:
                partitions_item = ExportPartition.from_dict(partitions_item_data)

                partitions.append(partitions_item)

        export = cls(
            id=id,
            name=name,
            tables=tables,
            granularity=granularity,
            bucket=bucket,
            prefix=prefix,
            credentials_set=credentials_set,
            enabled=enabled,
            cursor=cursor,
            endpoint=endpoint,
            region=region,
            backfill=backfill,
            last_run_at=last_run_at,
            last_success_at=last_success_at,
            last_error=last_error,
            consecutive_failures=consecutive_failures,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            partitions=partitions,
        )

        export.additional_properties = d
        return export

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

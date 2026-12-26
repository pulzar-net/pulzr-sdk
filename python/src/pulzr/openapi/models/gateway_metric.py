from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_metric_kind import GatewayMetricKind, check_gateway_metric_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_metric_dataset import GatewayMetricDataset


T = TypeVar("T", bound="GatewayMetric")


@_attrs_define
class GatewayMetric:
    """
    Attributes:
        name (str | Unset):
        timestamps (list[datetime.datetime] | Unset):
        datasets (list[GatewayMetricDataset] | Unset):
        kind (GatewayMetricKind | Unset):
    """

    name: str | Unset = UNSET
    timestamps: list[datetime.datetime] | Unset = UNSET
    datasets: list[GatewayMetricDataset] | Unset = UNSET
    kind: GatewayMetricKind | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        timestamps: list[str] | Unset = UNSET
        if not isinstance(self.timestamps, Unset):
            timestamps = []
            for timestamps_item_data in self.timestamps:
                timestamps_item = timestamps_item_data.isoformat()
                timestamps.append(timestamps_item)

        datasets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.datasets, Unset):
            datasets = []
            for datasets_item_data in self.datasets:
                datasets_item = datasets_item_data.to_dict()
                datasets.append(datasets_item)

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if timestamps is not UNSET:
            field_dict["timestamps"] = timestamps
        if datasets is not UNSET:
            field_dict["datasets"] = datasets
        if kind is not UNSET:
            field_dict["kind"] = kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_metric_dataset import GatewayMetricDataset  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _timestamps = d.pop("timestamps", UNSET)
        timestamps: list[datetime.datetime] | Unset = UNSET
        if _timestamps is not UNSET:
            timestamps = []
            for timestamps_item_data in _timestamps:
                timestamps_item = datetime.datetime.fromisoformat(timestamps_item_data)

                timestamps.append(timestamps_item)

        _datasets = d.pop("datasets", UNSET)
        datasets: list[GatewayMetricDataset] | Unset = UNSET
        if _datasets is not UNSET:
            datasets = []
            for datasets_item_data in _datasets:
                datasets_item = GatewayMetricDataset.from_dict(datasets_item_data)

                datasets.append(datasets_item)

        _kind = d.pop("kind", UNSET)
        kind: GatewayMetricKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_gateway_metric_kind(_kind)

        gateway_metric = cls(
            name=name,
            timestamps=timestamps,
            datasets=datasets,
            kind=kind,
        )

        gateway_metric.additional_properties = d
        return gateway_metric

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

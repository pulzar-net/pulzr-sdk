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

from ..models.panel_query_request_query_aggregate import (
    PanelQueryRequestQueryAggregate,
    check_panel_query_request_query_aggregate,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.panel_query_request_query_band import PanelQueryRequestQueryBand
    from ..models.uplink_filter import UplinkFilter


T = TypeVar("T", bound="PanelQueryRequestQuery")


@_attrs_define
class PanelQueryRequestQuery:
    """`field` or `fields`.

    Attributes:
        field (str | Unset): A decoded field name.
        fields (list[str] | Unset): Several fields; each is a series named by its field.
        aggregate (PanelQueryRequestQueryAggregate | Unset): `timeWeighted` weighs each reading by how long it held, the
            mean for a device that reports on change, and for a boolean the fraction of the bucket it was true. `rises`
            counts changes from 0 to anything else. Default: 'mean'.
        carry_forward (bool | Unset): Fill empty buckets with the last value before them, for at most `holdFor`.
        hold_for (str | Unset): How long a reading counts as current without a newer one. Default 2h.
        band (PanelQueryRequestQueryBand | Unset): A target range, `lo` and `hi` or `center` and `spread`, each a field
            (carried forward) or a number. Answered as `__lo` and `__hi` on every point.
        annotate (list[str] | Unset): Fields whose changes in the range are answered in `changes`.
        interval (str | Unset): Bucket width, n at least 1. Default from the range.
        devices (list[str] | str | Unset): DevEUIs; empty for every device. A `$variable` string means none selected
            yet.
        group_by (Literal['device'] | Unset): One series per device name.
        filter_ (list[UplinkFilter] | Unset):
    """

    field: str | Unset = UNSET
    fields: list[str] | Unset = UNSET
    aggregate: PanelQueryRequestQueryAggregate | Unset = "mean"
    carry_forward: bool | Unset = UNSET
    hold_for: str | Unset = UNSET
    band: PanelQueryRequestQueryBand | Unset = UNSET
    annotate: list[str] | Unset = UNSET
    interval: str | Unset = UNSET
    devices: list[str] | str | Unset = UNSET
    group_by: Literal["device"] | Unset = UNSET
    filter_: list[UplinkFilter] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        fields: list[str] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields

        aggregate: str | Unset = UNSET
        if not isinstance(self.aggregate, Unset):
            aggregate = self.aggregate

        carry_forward = self.carry_forward

        hold_for = self.hold_for

        band: dict[str, Any] | Unset = UNSET
        if not isinstance(self.band, Unset):
            band = self.band.to_dict()

        annotate: list[str] | Unset = UNSET
        if not isinstance(self.annotate, Unset):
            annotate = self.annotate

        interval = self.interval

        devices: list[str] | str | Unset
        if isinstance(self.devices, Unset):
            devices = UNSET
        elif isinstance(self.devices, list):
            devices = self.devices

        else:
            devices = self.devices

        group_by = self.group_by

        filter_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = []
            for filter_item_data in self.filter_:
                filter_item = filter_item_data.to_dict()
                filter_.append(filter_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field is not UNSET:
            field_dict["field"] = field
        if fields is not UNSET:
            field_dict["fields"] = fields
        if aggregate is not UNSET:
            field_dict["aggregate"] = aggregate
        if carry_forward is not UNSET:
            field_dict["carryForward"] = carry_forward
        if hold_for is not UNSET:
            field_dict["holdFor"] = hold_for
        if band is not UNSET:
            field_dict["band"] = band
        if annotate is not UNSET:
            field_dict["annotate"] = annotate
        if interval is not UNSET:
            field_dict["interval"] = interval
        if devices is not UNSET:
            field_dict["devices"] = devices
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if filter_ is not UNSET:
            field_dict["filter"] = filter_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.panel_query_request_query_band import PanelQueryRequestQueryBand  # noqa: PLC0415
        from ..models.uplink_filter import UplinkFilter  # noqa: PLC0415

        d = dict(src_dict)
        field = d.pop("field", UNSET)

        fields = cast(list[str], d.pop("fields", UNSET))

        _aggregate = d.pop("aggregate", UNSET)
        aggregate: PanelQueryRequestQueryAggregate | Unset
        if isinstance(_aggregate, Unset):
            aggregate = UNSET
        else:
            aggregate = check_panel_query_request_query_aggregate(_aggregate)

        carry_forward = d.pop("carryForward", UNSET)

        hold_for = d.pop("holdFor", UNSET)

        _band = d.pop("band", UNSET)
        band: PanelQueryRequestQueryBand | Unset
        if isinstance(_band, Unset):
            band = UNSET
        else:
            band = PanelQueryRequestQueryBand.from_dict(_band)

        annotate = cast(list[str], d.pop("annotate", UNSET))

        interval = d.pop("interval", UNSET)

        def _parse_devices(data: object) -> list[str] | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                devices_type_0 = cast(list[str], data)

                return devices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str | Unset, data)

        devices = _parse_devices(d.pop("devices", UNSET))

        group_by = cast(Literal["device"] | Unset, d.pop("groupBy", UNSET))
        if group_by != "device" and not isinstance(group_by, Unset):
            raise ValueError(f"groupBy must match const 'device', got '{group_by}'")

        _filter_ = d.pop("filter", UNSET)
        filter_: list[UplinkFilter] | Unset = UNSET
        if _filter_ is not UNSET:
            filter_ = []
            for filter_item_data in _filter_:
                filter_item = UplinkFilter.from_dict(filter_item_data)

                filter_.append(filter_item)

        panel_query_request_query = cls(
            field=field,
            fields=fields,
            aggregate=aggregate,
            carry_forward=carry_forward,
            hold_for=hold_for,
            band=band,
            annotate=annotate,
            interval=interval,
            devices=devices,
            group_by=group_by,
            filter_=filter_,
        )

        panel_query_request_query.additional_properties = d
        return panel_query_request_query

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

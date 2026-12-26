from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ApplicationUsage")


@_attrs_define
class ApplicationUsage:
    """
    Attributes:
        application_id (UUID):
        name (str): The application's name, or its id when the LNS could not be asked.
        uplinks (int):
        peak_devices (int):
        gb_month (str):
        peak_gb (str):
        bills_storage (bool):
        bills_storage_from (datetime.date | None):
        note (None | str):
    """

    application_id: UUID
    name: str
    uplinks: int
    peak_devices: int
    gb_month: str
    peak_gb: str
    bills_storage: bool
    bills_storage_from: datetime.date | None
    note: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        application_id = str(self.application_id)

        name = self.name

        uplinks = self.uplinks

        peak_devices = self.peak_devices

        gb_month = self.gb_month

        peak_gb = self.peak_gb

        bills_storage = self.bills_storage

        bills_storage_from: None | str
        if isinstance(self.bills_storage_from, datetime.date):
            bills_storage_from = self.bills_storage_from.isoformat()
        else:
            bills_storage_from = self.bills_storage_from

        note: None | str
        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "applicationId": application_id,
                "name": name,
                "uplinks": uplinks,
                "peakDevices": peak_devices,
                "gbMonth": gb_month,
                "peakGb": peak_gb,
                "billsStorage": bills_storage,
                "billsStorageFrom": bills_storage_from,
                "note": note,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        application_id = UUID(d.pop("applicationId"))

        name = d.pop("name")

        uplinks = d.pop("uplinks")

        peak_devices = d.pop("peakDevices")

        gb_month = d.pop("gbMonth")

        peak_gb = d.pop("peakGb")

        bills_storage = d.pop("billsStorage")

        def _parse_bills_storage_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bills_storage_from_type_0 = datetime.date.fromisoformat(data)

                return bills_storage_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        bills_storage_from = _parse_bills_storage_from(d.pop("billsStorageFrom"))

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        application_usage = cls(
            application_id=application_id,
            name=name,
            uplinks=uplinks,
            peak_devices=peak_devices,
            gb_month=gb_month,
            peak_gb=peak_gb,
            bills_storage=bills_storage,
            bills_storage_from=bills_storage_from,
            note=note,
        )

        application_usage.additional_properties = d
        return application_usage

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

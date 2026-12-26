from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.beacon_search_search_gateway import BeaconSearchSearchGateway


T = TypeVar("T", bound="BeaconSearchSearch")


@_attrs_define
class BeaconSearchSearch:
    """
    Attributes:
        id (str | Unset):
        mac (str | Unset):
        open_ (bool | Unset):
        started_at (datetime.datetime | Unset):
        until (datetime.datetime | Unset):
        requested_by (str | Unset):
        gateways (list[BeaconSearchSearchGateway] | Unset):
    """

    id: str | Unset = UNSET
    mac: str | Unset = UNSET
    open_: bool | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    until: datetime.datetime | Unset = UNSET
    requested_by: str | Unset = UNSET
    gateways: list[BeaconSearchSearchGateway] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        mac = self.mac

        open_ = self.open_

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        until: str | Unset = UNSET
        if not isinstance(self.until, Unset):
            until = self.until.isoformat()

        requested_by = self.requested_by

        gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = []
            for gateways_item_data in self.gateways:
                gateways_item = gateways_item_data.to_dict()
                gateways.append(gateways_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if mac is not UNSET:
            field_dict["mac"] = mac
        if open_ is not UNSET:
            field_dict["open"] = open_
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if until is not UNSET:
            field_dict["until"] = until
        if requested_by is not UNSET:
            field_dict["requestedBy"] = requested_by
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beacon_search_search_gateway import BeaconSearchSearchGateway  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        mac = d.pop("mac", UNSET)

        open_ = d.pop("open", UNSET)

        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        _until = d.pop("until", UNSET)
        until: datetime.datetime | Unset
        if isinstance(_until, Unset):
            until = UNSET
        else:
            until = datetime.datetime.fromisoformat(_until)

        requested_by = d.pop("requestedBy", UNSET)

        _gateways = d.pop("gateways", UNSET)
        gateways: list[BeaconSearchSearchGateway] | Unset = UNSET
        if _gateways is not UNSET:
            gateways = []
            for gateways_item_data in _gateways:
                gateways_item = BeaconSearchSearchGateway.from_dict(gateways_item_data)

                gateways.append(gateways_item)

        beacon_search_search = cls(
            id=id,
            mac=mac,
            open_=open_,
            started_at=started_at,
            until=until,
            requested_by=requested_by,
            gateways=gateways,
        )

        beacon_search_search.additional_properties = d
        return beacon_search_search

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

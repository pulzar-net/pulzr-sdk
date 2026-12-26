from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_topology_response_edge_kind import (
    GetTopologyResponseEdgeKind,
    check_get_topology_response_edge_kind,
)
from ..models.get_topology_response_edge_source import (
    GetTopologyResponseEdgeSource,
    check_get_topology_response_edge_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_topology_response_edge_quality import (
        GetTopologyResponseEdgeQuality,
    )


T = TypeVar("T", bound="GetTopologyResponseEdge")


@_attrs_define
class GetTopologyResponseEdge:
    """
    Attributes:
        from_ (str):
        to (str):
        kind (GetTopologyResponseEdgeKind):
        protocol (str):
        quality (GetTopologyResponseEdgeQuality | Unset): As the protocol measures it. `rssi` and `snr` for LoRaWAN and
            Bluetooth, `bus` and `unit` for Modbus; `best` marks the gateway that heard the device's newest uplink best.
        source (GetTopologyResponseEdgeSource | Unset):
        first_seen (datetime.datetime | Unset):
        last_seen (datetime.datetime | Unset):
    """

    from_: str
    to: str
    kind: GetTopologyResponseEdgeKind
    protocol: str
    quality: GetTopologyResponseEdgeQuality | Unset = UNSET
    source: GetTopologyResponseEdgeSource | Unset = UNSET
    first_seen: datetime.datetime | Unset = UNSET
    last_seen: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        kind: str = self.kind

        protocol = self.protocol

        quality: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quality, Unset):
            quality = self.quality.to_dict()

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        first_seen: str | Unset = UNSET
        if not isinstance(self.first_seen, Unset):
            first_seen = self.first_seen.isoformat()

        last_seen: str | Unset = UNSET
        if not isinstance(self.last_seen, Unset):
            last_seen = self.last_seen.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from": from_,
                "to": to,
                "kind": kind,
                "protocol": protocol,
            }
        )
        if quality is not UNSET:
            field_dict["quality"] = quality
        if source is not UNSET:
            field_dict["source"] = source
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_topology_response_edge_quality import (
            GetTopologyResponseEdgeQuality,  # noqa: PLC0415
        )

        d = dict(src_dict)
        from_ = d.pop("from")

        to = d.pop("to")

        kind = check_get_topology_response_edge_kind(d.pop("kind"))

        protocol = d.pop("protocol")

        _quality = d.pop("quality", UNSET)
        quality: GetTopologyResponseEdgeQuality | Unset
        if isinstance(_quality, Unset):
            quality = UNSET
        else:
            quality = GetTopologyResponseEdgeQuality.from_dict(_quality)

        _source = d.pop("source", UNSET)
        source: GetTopologyResponseEdgeSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_get_topology_response_edge_source(_source)

        _first_seen = d.pop("firstSeen", UNSET)
        first_seen: datetime.datetime | Unset
        if isinstance(_first_seen, Unset):
            first_seen = UNSET
        else:
            first_seen = datetime.datetime.fromisoformat(_first_seen)

        _last_seen = d.pop("lastSeen", UNSET)
        last_seen: datetime.datetime | Unset
        if isinstance(_last_seen, Unset):
            last_seen = UNSET
        else:
            last_seen = datetime.datetime.fromisoformat(_last_seen)

        get_topology_response_edge = cls(
            from_=from_,
            to=to,
            kind=kind,
            protocol=protocol,
            quality=quality,
            source=source,
            first_seen=first_seen,
            last_seen=last_seen,
        )

        get_topology_response_edge.additional_properties = d
        return get_topology_response_edge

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

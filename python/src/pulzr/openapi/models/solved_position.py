from __future__ import annotations

import datetime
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

from ..models.solved_position_method import (
    SolvedPositionMethod,
    check_solved_position_method,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solved_position_gateway import SolvedPositionGateway


T = TypeVar("T", bound="SolvedPosition")


@_attrs_define
class SolvedPosition:
    """
    Attributes:
        latitude (float):
        longitude (float):
        source (Literal['solved']):
        accuracy_m (float): About a one-sigma radius, in metres.
        method (SolvedPositionMethod):
        time (datetime.datetime | Unset): The newest uplink the solve used.
        uplinks (int | Unset):
        gateways (list[SolvedPositionGateway] | Unset): Every gateway the solve used. Only Pulzr-operated gateways and
            the org's own are ever used.
    """

    latitude: float
    longitude: float
    source: Literal["solved"]
    accuracy_m: float
    method: SolvedPositionMethod
    time: datetime.datetime | Unset = UNSET
    uplinks: int | Unset = UNSET
    gateways: list[SolvedPositionGateway] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        latitude = self.latitude

        longitude = self.longitude

        source = self.source

        accuracy_m = self.accuracy_m

        method: str = self.method

        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()

        uplinks = self.uplinks

        gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = []
            for gateways_item_data in self.gateways:
                gateways_item = gateways_item_data.to_dict()
                gateways.append(gateways_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "latitude": latitude,
                "longitude": longitude,
                "source": source,
                "accuracyM": accuracy_m,
                "method": method,
            }
        )
        if time is not UNSET:
            field_dict["time"] = time
        if uplinks is not UNSET:
            field_dict["uplinks"] = uplinks
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solved_position_gateway import SolvedPositionGateway  # noqa: PLC0415

        d = dict(src_dict)
        latitude = d.pop("latitude")

        longitude = d.pop("longitude")

        source = cast(Literal["solved"], d.pop("source"))
        if source != "solved":
            raise ValueError(f"source must match const 'solved', got '{source}'")

        accuracy_m = d.pop("accuracyM")

        method = check_solved_position_method(d.pop("method"))

        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time, Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)

        uplinks = d.pop("uplinks", UNSET)

        _gateways = d.pop("gateways", UNSET)
        gateways: list[SolvedPositionGateway] | Unset = UNSET
        if _gateways is not UNSET:
            gateways = []
            for gateways_item_data in _gateways:
                gateways_item = SolvedPositionGateway.from_dict(gateways_item_data)

                gateways.append(gateways_item)

        solved_position = cls(
            latitude=latitude,
            longitude=longitude,
            source=source,
            accuracy_m=accuracy_m,
            method=method,
            time=time,
            uplinks=uplinks,
            gateways=gateways,
        )

        solved_position.additional_properties = d
        return solved_position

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

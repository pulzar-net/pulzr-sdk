from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.beacon_search_frame_parsed_type_0 import BeaconSearchFrameParsedType0


T = TypeVar("T", bound="BeaconSearchFrame")


@_attrs_define
class BeaconSearchFrame:
    """
    Attributes:
        time (datetime.datetime | Unset):
        gateway_id (str | Unset):
        rssi (int | None | Unset):
        adv_type (int | None | Unset):
        raw (None | str | Unset): The advertisement, hex.
        parsed (BeaconSearchFrameParsedType0 | None | Unset):
    """

    time: datetime.datetime | Unset = UNSET
    gateway_id: str | Unset = UNSET
    rssi: int | None | Unset = UNSET
    adv_type: int | None | Unset = UNSET
    raw: None | str | Unset = UNSET
    parsed: BeaconSearchFrameParsedType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.beacon_search_frame_parsed_type_0 import (
            BeaconSearchFrameParsedType0,  # noqa: PLC0415
        )

        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()

        gateway_id = self.gateway_id

        rssi: int | None | Unset
        if isinstance(self.rssi, Unset):
            rssi = UNSET
        else:
            rssi = self.rssi

        adv_type: int | None | Unset
        if isinstance(self.adv_type, Unset):
            adv_type = UNSET
        else:
            adv_type = self.adv_type

        raw: None | str | Unset
        if isinstance(self.raw, Unset):
            raw = UNSET
        else:
            raw = self.raw

        parsed: dict[str, Any] | None | Unset
        if isinstance(self.parsed, Unset):
            parsed = UNSET
        elif isinstance(self.parsed, BeaconSearchFrameParsedType0):
            parsed = self.parsed.to_dict()
        else:
            parsed = self.parsed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if rssi is not UNSET:
            field_dict["rssi"] = rssi
        if adv_type is not UNSET:
            field_dict["advType"] = adv_type
        if raw is not UNSET:
            field_dict["raw"] = raw
        if parsed is not UNSET:
            field_dict["parsed"] = parsed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beacon_search_frame_parsed_type_0 import (
            BeaconSearchFrameParsedType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time, Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)

        gateway_id = d.pop("gatewayId", UNSET)

        def _parse_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rssi = _parse_rssi(d.pop("rssi", UNSET))

        def _parse_adv_type(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        adv_type = _parse_adv_type(d.pop("advType", UNSET))

        def _parse_raw(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        raw = _parse_raw(d.pop("raw", UNSET))

        def _parse_parsed(data: object) -> BeaconSearchFrameParsedType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parsed_type_0 = BeaconSearchFrameParsedType0.from_dict(data)

                return parsed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BeaconSearchFrameParsedType0 | None | Unset, data)

        parsed = _parse_parsed(d.pop("parsed", UNSET))

        beacon_search_frame = cls(
            time=time,
            gateway_id=gateway_id,
            rssi=rssi,
            adv_type=adv_type,
            raw=raw,
            parsed=parsed,
        )

        beacon_search_frame.additional_properties = d
        return beacon_search_frame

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

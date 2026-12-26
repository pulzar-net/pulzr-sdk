from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.position import Position
    from ..models.solved_position import SolvedPosition


T = TypeVar("T", bound="DeviceLocation")


@_attrs_define
class DeviceLocation:
    """
    Attributes:
        dev_eui (str | Unset):
        location (None | Position | SolvedPosition | Unset): The device's own position, else the hand-set one, else the
            solved one, else its gateway's.
        reported (None | Position | Unset):
        manual (None | Position | Unset): The hand-set position, with `time` and `setBy`.
        solved (None | SolvedPosition | Unset):
        gateway (None | Position | Unset):
        history (list[SolvedPosition] | Unset):
    """

    dev_eui: str | Unset = UNSET
    location: None | Position | SolvedPosition | Unset = UNSET
    reported: None | Position | Unset = UNSET
    manual: None | Position | Unset = UNSET
    solved: None | SolvedPosition | Unset = UNSET
    gateway: None | Position | Unset = UNSET
    history: list[SolvedPosition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.position import Position  # noqa: PLC0415
        from ..models.solved_position import SolvedPosition  # noqa: PLC0415

        dev_eui = self.dev_eui

        location: dict[str, Any] | None | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        elif isinstance(self.location, Position):
            location = self.location.to_dict()
        elif isinstance(self.location, SolvedPosition):
            location = self.location.to_dict()
        else:
            location = self.location

        reported: dict[str, Any] | None | Unset
        if isinstance(self.reported, Unset):
            reported = UNSET
        elif isinstance(self.reported, Position):
            reported = self.reported.to_dict()
        else:
            reported = self.reported

        manual: dict[str, Any] | None | Unset
        if isinstance(self.manual, Unset):
            manual = UNSET
        elif isinstance(self.manual, Position):
            manual = self.manual.to_dict()
        else:
            manual = self.manual

        solved: dict[str, Any] | None | Unset
        if isinstance(self.solved, Unset):
            solved = UNSET
        elif isinstance(self.solved, SolvedPosition):
            solved = self.solved.to_dict()
        else:
            solved = self.solved

        gateway: dict[str, Any] | None | Unset
        if isinstance(self.gateway, Unset):
            gateway = UNSET
        elif isinstance(self.gateway, Position):
            gateway = self.gateway.to_dict()
        else:
            gateway = self.gateway

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if location is not UNSET:
            field_dict["location"] = location
        if reported is not UNSET:
            field_dict["reported"] = reported
        if manual is not UNSET:
            field_dict["manual"] = manual
        if solved is not UNSET:
            field_dict["solved"] = solved
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.position import Position  # noqa: PLC0415
        from ..models.solved_position import SolvedPosition  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        def _parse_location(data: object) -> None | Position | SolvedPosition | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_type_0 = Position.from_dict(data)

                return location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_type_1 = SolvedPosition.from_dict(data)

                return location_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Position | SolvedPosition | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        def _parse_reported(data: object) -> None | Position | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reported_type_0 = Position.from_dict(data)

                return reported_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Position | Unset, data)

        reported = _parse_reported(d.pop("reported", UNSET))

        def _parse_manual(data: object) -> None | Position | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                manual_type_0 = Position.from_dict(data)

                return manual_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Position | Unset, data)

        manual = _parse_manual(d.pop("manual", UNSET))

        def _parse_solved(data: object) -> None | SolvedPosition | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                solved_type_0 = SolvedPosition.from_dict(data)

                return solved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SolvedPosition | Unset, data)

        solved = _parse_solved(d.pop("solved", UNSET))

        def _parse_gateway(data: object) -> None | Position | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gateway_type_0 = Position.from_dict(data)

                return gateway_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Position | Unset, data)

        gateway = _parse_gateway(d.pop("gateway", UNSET))

        _history = d.pop("history", UNSET)
        history: list[SolvedPosition] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = SolvedPosition.from_dict(history_item_data)

                history.append(history_item)

        device_location = cls(
            dev_eui=dev_eui,
            location=location,
            reported=reported,
            manual=manual,
            solved=solved,
            gateway=gateway,
            history=history,
        )

        device_location.additional_properties = d
        return device_location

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

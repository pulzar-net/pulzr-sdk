from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.basic_station_credential import BasicStationCredential


T = TypeVar("T", bound="BasicStationStatusCredentials")


@_attrs_define
class BasicStationStatusCredentials:
    """
    Attributes:
        cups (BasicStationCredential | None | Unset):
        tc (BasicStationCredential | None | Unset):
    """

    cups: BasicStationCredential | None | Unset = UNSET
    tc: BasicStationCredential | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.basic_station_credential import BasicStationCredential  # noqa: PLC0415

        cups: dict[str, Any] | None | Unset
        if isinstance(self.cups, Unset):
            cups = UNSET
        elif isinstance(self.cups, BasicStationCredential):
            cups = self.cups.to_dict()
        else:
            cups = self.cups

        tc: dict[str, Any] | None | Unset
        if isinstance(self.tc, Unset):
            tc = UNSET
        elif isinstance(self.tc, BasicStationCredential):
            tc = self.tc.to_dict()
        else:
            tc = self.tc

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cups is not UNSET:
            field_dict["cups"] = cups
        if tc is not UNSET:
            field_dict["tc"] = tc

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.basic_station_credential import BasicStationCredential  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_cups(data: object) -> BasicStationCredential | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cups_type_0 = BasicStationCredential.from_dict(data)

                return cups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BasicStationCredential | None | Unset, data)

        cups = _parse_cups(d.pop("cups", UNSET))

        def _parse_tc(data: object) -> BasicStationCredential | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tc_type_0 = BasicStationCredential.from_dict(data)

                return tc_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BasicStationCredential | None | Unset, data)

        tc = _parse_tc(d.pop("tc", UNSET))

        basic_station_status_credentials = cls(
            cups=cups,
            tc=tc,
        )

        basic_station_status_credentials.additional_properties = d
        return basic_station_status_credentials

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

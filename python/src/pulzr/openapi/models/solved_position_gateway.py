from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.solved_position_gateway_operator import (
    SolvedPositionGatewayOperator,
    check_solved_position_gateway_operator,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SolvedPositionGateway")


@_attrs_define
class SolvedPositionGateway:
    """
    Attributes:
        gateway_id (str | Unset):
        operator (SolvedPositionGatewayOperator | Unset):
        rssi (float | Unset):
        snr (float | None | Unset):
        fine_timestamp (bool | Unset):
    """

    gateway_id: str | Unset = UNSET
    operator: SolvedPositionGatewayOperator | Unset = UNSET
    rssi: float | Unset = UNSET
    snr: float | None | Unset = UNSET
    fine_timestamp: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator

        rssi = self.rssi

        snr: float | None | Unset
        if isinstance(self.snr, Unset):
            snr = UNSET
        else:
            snr = self.snr

        fine_timestamp = self.fine_timestamp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if operator is not UNSET:
            field_dict["operator"] = operator
        if rssi is not UNSET:
            field_dict["rssi"] = rssi
        if snr is not UNSET:
            field_dict["snr"] = snr
        if fine_timestamp is not UNSET:
            field_dict["fineTimestamp"] = fine_timestamp

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        _operator = d.pop("operator", UNSET)
        operator: SolvedPositionGatewayOperator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = check_solved_position_gateway_operator(_operator)

        rssi = d.pop("rssi", UNSET)

        def _parse_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        snr = _parse_snr(d.pop("snr", UNSET))

        fine_timestamp = d.pop("fineTimestamp", UNSET)

        solved_position_gateway = cls(
            gateway_id=gateway_id,
            operator=operator,
            rssi=rssi,
            snr=snr,
            fine_timestamp=fine_timestamp,
        )

        solved_position_gateway.additional_properties = d
        return solved_position_gateway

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

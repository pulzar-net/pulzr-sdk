from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.coverage_gateway_operator import (
    CoverageGatewayOperator,
    check_coverage_gateway_operator,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CoverageGateway")


@_attrs_define
class CoverageGateway:
    """
    Attributes:
        gateway_id (str | Unset):
        name (None | str | Unset):
        operator (CoverageGatewayOperator | Unset):
        cells (int | Unset):
        samples (int | Unset):
        last_at (datetime.datetime | Unset):
    """

    gateway_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    operator: CoverageGatewayOperator | Unset = UNSET
    cells: int | Unset = UNSET
    samples: int | Unset = UNSET
    last_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator

        cells = self.cells

        samples = self.samples

        last_at: str | Unset = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if name is not UNSET:
            field_dict["name"] = name
        if operator is not UNSET:
            field_dict["operator"] = operator
        if cells is not UNSET:
            field_dict["cells"] = cells
        if samples is not UNSET:
            field_dict["samples"] = samples
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        _operator = d.pop("operator", UNSET)
        operator: CoverageGatewayOperator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = check_coverage_gateway_operator(_operator)

        cells = d.pop("cells", UNSET)

        samples = d.pop("samples", UNSET)

        _last_at = d.pop("lastAt", UNSET)
        last_at: datetime.datetime | Unset
        if isinstance(_last_at, Unset):
            last_at = UNSET
        else:
            last_at = datetime.datetime.fromisoformat(_last_at)

        coverage_gateway = cls(
            gateway_id=gateway_id,
            name=name,
            operator=operator,
            cells=cells,
            samples=samples,
            last_at=last_at,
        )

        coverage_gateway.additional_properties = d
        return coverage_gateway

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

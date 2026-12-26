from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_setting_changed_data_state import (
    GatewaySettingChangedDataState,
    check_gateway_setting_changed_data_state,
)

T = TypeVar("T", bound="GatewaySettingChangedData")


@_attrs_define
class GatewaySettingChangedData:
    """A change to a gateway's settings reached a final state. `gateway` is the gateway id.

    Attributes:
        gateway (str):
        area (str):
        state (GatewaySettingChangedDataState):
        change (int):
        batch (str):
        by (None | str): Who asked.
        error (None | str):
    """

    gateway: str
    area: str
    state: GatewaySettingChangedDataState
    change: int
    batch: str
    by: None | str
    error: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway

        area = self.area

        state: str = self.state

        change = self.change

        batch = self.batch

        by: None | str
        by = self.by

        error: None | str
        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
                "area": area,
                "state": state,
                "change": change,
                "batch": batch,
                "by": by,
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway = d.pop("gateway")

        area = d.pop("area")

        state = check_gateway_setting_changed_data_state(d.pop("state"))

        change = d.pop("change")

        batch = d.pop("batch")

        def _parse_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        by = _parse_by(d.pop("by"))

        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))

        gateway_setting_changed_data = cls(
            gateway=gateway,
            area=area,
            state=state,
            change=change,
            batch=batch,
            by=by,
            error=error,
        )

        gateway_setting_changed_data.additional_properties = d
        return gateway_setting_changed_data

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

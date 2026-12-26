from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_setting_change import GatewaySettingChange


T = TypeVar("T", bound="ChangeGatewaySettingsResponse")


@_attrs_define
class ChangeGatewaySettingsResponse:
    """
    Attributes:
        batch (UUID | Unset):
        bytes_ (int | Unset):
        rows (list[GatewaySettingChange] | Unset):
    """

    batch: UUID | Unset = UNSET
    bytes_: int | Unset = UNSET
    rows: list[GatewaySettingChange] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        batch: str | Unset = UNSET
        if not isinstance(self.batch, Unset):
            batch = str(self.batch)

        bytes_ = self.bytes_

        rows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data.to_dict()
                rows.append(rows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if batch is not UNSET:
            field_dict["batch"] = batch
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if rows is not UNSET:
            field_dict["rows"] = rows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_setting_change import GatewaySettingChange  # noqa: PLC0415

        d = dict(src_dict)
        _batch = d.pop("batch", UNSET)
        batch: UUID | Unset
        if isinstance(_batch, Unset):
            batch = UNSET
        else:
            batch = UUID(_batch)

        bytes_ = d.pop("bytes", UNSET)

        _rows = d.pop("rows", UNSET)
        rows: list[GatewaySettingChange] | Unset = UNSET
        if _rows is not UNSET:
            rows = []
            for rows_item_data in _rows:
                rows_item = GatewaySettingChange.from_dict(rows_item_data)

                rows.append(rows_item)

        change_gateway_settings_response = cls(
            batch=batch,
            bytes_=bytes_,
            rows=rows,
        )

        change_gateway_settings_response.additional_properties = d
        return change_gateway_settings_response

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

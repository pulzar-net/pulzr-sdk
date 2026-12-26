from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_gateway_isolated_devices_response_result_item_radio import (
        GetGatewayIsolatedDevicesResponseResultItemRadio,
    )


T = TypeVar("T", bound="GetGatewayIsolatedDevicesResponseResultItem")


@_attrs_define
class GetGatewayIsolatedDevicesResponseResultItem:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        transport (str):
        gateway_id (str):
        radio (GetGatewayIsolatedDevicesResponseResultItemRadio):
        since (datetime.datetime):
    """

    dev_eui: str
    name: None | str
    transport: str
    gateway_id: str
    radio: GetGatewayIsolatedDevicesResponseResultItemRadio
    since: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        transport = self.transport

        gateway_id = self.gateway_id

        radio = self.radio.to_dict()

        since = self.since.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "transport": transport,
                "gatewayId": gateway_id,
                "radio": radio,
                "since": since,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_isolated_devices_response_result_item_radio import (
            GetGatewayIsolatedDevicesResponseResultItemRadio,  # noqa: PLC0415
        )

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        transport = d.pop("transport")

        gateway_id = d.pop("gatewayId")

        radio = GetGatewayIsolatedDevicesResponseResultItemRadio.from_dict(
            d.pop("radio")
        )

        since = datetime.datetime.fromisoformat(d.pop("since"))

        get_gateway_isolated_devices_response_result_item = cls(
            dev_eui=dev_eui,
            name=name,
            transport=transport,
            gateway_id=gateway_id,
            radio=radio,
            since=since,
        )

        get_gateway_isolated_devices_response_result_item.additional_properties = d
        return get_gateway_isolated_devices_response_result_item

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

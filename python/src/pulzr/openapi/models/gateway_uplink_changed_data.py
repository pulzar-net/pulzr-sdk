from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_uplink_changed_data_from_type_0 import (
    GatewayUplinkChangedDataFromType0,
    check_gateway_uplink_changed_data_from_type_0,
)
from ..models.gateway_uplink_changed_data_to import (
    GatewayUplinkChangedDataTo,
    check_gateway_uplink_changed_data_to,
)

T = TypeVar("T", bound="GatewayUplinkChangedData")


@_attrs_define
class GatewayUplinkChangedData:
    """A gateway's traffic moved to another uplink: a failover, or the recovery from one. `gateway` is the gateway id.

    Attributes:
        gateway (str):
        from_ (GatewayUplinkChangedDataFromType0 | None):
        to (GatewayUplinkChangedDataTo):
        at (datetime.datetime):
    """

    gateway: str
    from_: GatewayUplinkChangedDataFromType0 | None
    to: GatewayUplinkChangedDataTo
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway

        from_: None | str
        if isinstance(self.from_, str):
            from_ = self.from_
        else:
            from_ = self.from_

        to: str = self.to

        at = self.at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
                "from": from_,
                "to": to,
                "at": at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway = d.pop("gateway")

        def _parse_from_(data: object) -> GatewayUplinkChangedDataFromType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_0 = check_gateway_uplink_changed_data_from_type_0(data)

                return from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayUplinkChangedDataFromType0 | None, data)

        from_ = _parse_from_(d.pop("from"))

        to = check_gateway_uplink_changed_data_to(d.pop("to"))

        at = datetime.datetime.fromisoformat(d.pop("at"))

        gateway_uplink_changed_data = cls(
            gateway=gateway,
            from_=from_,
            to=to,
            at=at,
        )

        gateway_uplink_changed_data.additional_properties = d
        return gateway_uplink_changed_data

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_gateway_addons_response_modem_kind import (
    ListGatewayAddonsResponseModemKind,
    check_list_gateway_addons_response_modem_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListGatewayAddonsResponseModem")


@_attrs_define
class ListGatewayAddonsResponseModem:
    """
    Attributes:
        id (str | Unset):
        kind (ListGatewayAddonsResponseModemKind | Unset):
        label (str | Unset):
        port (None | str | Unset):
        driver (None | str | Unset): Bound once the add-on's drivers are loaded.
        vid (None | str | Unset):
        pid (None | str | Unset):
    """

    id: str | Unset = UNSET
    kind: ListGatewayAddonsResponseModemKind | Unset = UNSET
    label: str | Unset = UNSET
    port: None | str | Unset = UNSET
    driver: None | str | Unset = UNSET
    vid: None | str | Unset = UNSET
    pid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        label = self.label

        port: None | str | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        driver: None | str | Unset
        if isinstance(self.driver, Unset):
            driver = UNSET
        else:
            driver = self.driver

        vid: None | str | Unset
        if isinstance(self.vid, Unset):
            vid = UNSET
        else:
            vid = self.vid

        pid: None | str | Unset
        if isinstance(self.pid, Unset):
            pid = UNSET
        else:
            pid = self.pid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if label is not UNSET:
            field_dict["label"] = label
        if port is not UNSET:
            field_dict["port"] = port
        if driver is not UNSET:
            field_dict["driver"] = driver
        if vid is not UNSET:
            field_dict["vid"] = vid
        if pid is not UNSET:
            field_dict["pid"] = pid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: ListGatewayAddonsResponseModemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_list_gateway_addons_response_modem_kind(_kind)

        label = d.pop("label", UNSET)

        def _parse_port(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_driver(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        driver = _parse_driver(d.pop("driver", UNSET))

        def _parse_vid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vid = _parse_vid(d.pop("vid", UNSET))

        def _parse_pid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pid = _parse_pid(d.pop("pid", UNSET))

        list_gateway_addons_response_modem = cls(
            id=id,
            kind=kind,
            label=label,
            port=port,
            driver=driver,
            vid=vid,
            pid=pid,
        )

        list_gateway_addons_response_modem.additional_properties = d
        return list_gateway_addons_response_modem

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GenerateDeviceKeyResponse")


@_attrs_define
class GenerateDeviceKeyResponse:
    """
    Attributes:
        dev_eui (str | Unset):
        key (str | Unset):
        device_id (str | Unset):
        has_key (bool | Unset):
        fingerprint (None | str | Unset):
        pending (bool | Unset):
        pending_fingerprint (None | str | Unset):
        factory_fingerprint (None | str | Unset):
        is_factory (bool | Unset):
    """

    dev_eui: str | Unset = UNSET
    key: str | Unset = UNSET
    device_id: str | Unset = UNSET
    has_key: bool | Unset = UNSET
    fingerprint: None | str | Unset = UNSET
    pending: bool | Unset = UNSET
    pending_fingerprint: None | str | Unset = UNSET
    factory_fingerprint: None | str | Unset = UNSET
    is_factory: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        key = self.key

        device_id = self.device_id

        has_key = self.has_key

        fingerprint: None | str | Unset
        if isinstance(self.fingerprint, Unset):
            fingerprint = UNSET
        else:
            fingerprint = self.fingerprint

        pending = self.pending

        pending_fingerprint: None | str | Unset
        if isinstance(self.pending_fingerprint, Unset):
            pending_fingerprint = UNSET
        else:
            pending_fingerprint = self.pending_fingerprint

        factory_fingerprint: None | str | Unset
        if isinstance(self.factory_fingerprint, Unset):
            factory_fingerprint = UNSET
        else:
            factory_fingerprint = self.factory_fingerprint

        is_factory = self.is_factory

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if key is not UNSET:
            field_dict["key"] = key
        if device_id is not UNSET:
            field_dict["deviceId"] = device_id
        if has_key is not UNSET:
            field_dict["hasKey"] = has_key
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if pending is not UNSET:
            field_dict["pending"] = pending
        if pending_fingerprint is not UNSET:
            field_dict["pendingFingerprint"] = pending_fingerprint
        if factory_fingerprint is not UNSET:
            field_dict["factoryFingerprint"] = factory_fingerprint
        if is_factory is not UNSET:
            field_dict["isFactory"] = is_factory

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        key = d.pop("key", UNSET)

        device_id = d.pop("deviceId", UNSET)

        has_key = d.pop("hasKey", UNSET)

        def _parse_fingerprint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fingerprint = _parse_fingerprint(d.pop("fingerprint", UNSET))

        pending = d.pop("pending", UNSET)

        def _parse_pending_fingerprint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pending_fingerprint = _parse_pending_fingerprint(
            d.pop("pendingFingerprint", UNSET)
        )

        def _parse_factory_fingerprint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        factory_fingerprint = _parse_factory_fingerprint(
            d.pop("factoryFingerprint", UNSET)
        )

        is_factory = d.pop("isFactory", UNSET)

        generate_device_key_response = cls(
            dev_eui=dev_eui,
            key=key,
            device_id=device_id,
            has_key=has_key,
            fingerprint=fingerprint,
            pending=pending,
            pending_fingerprint=pending_fingerprint,
            factory_fingerprint=factory_fingerprint,
            is_factory=is_factory,
        )

        generate_device_key_response.additional_properties = d
        return generate_device_key_response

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingRegistrationResultItem")


@_attrs_define
class OnboardingRegistrationResultItem:
    """
    Attributes:
        dev_eui (None | str):
        ok (bool):
        created (bool | Unset): False when the device already existed and was updated.
        error (str | Unset):
    """

    dev_eui: None | str
    ok: bool
    created: bool | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui: None | str
        dev_eui = self.dev_eui

        ok = self.ok

        created = self.created

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "ok": ok,
            }
        )
        if created is not UNSET:
            field_dict["created"] = created
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_dev_eui(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dev_eui = _parse_dev_eui(d.pop("devEui"))

        ok = d.pop("ok")

        created = d.pop("created", UNSET)

        error = d.pop("error", UNSET)

        onboarding_registration_result_item = cls(
            dev_eui=dev_eui,
            ok=ok,
            created=created,
            error=error,
        )

        onboarding_registration_result_item.additional_properties = d
        return onboarding_registration_result_item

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

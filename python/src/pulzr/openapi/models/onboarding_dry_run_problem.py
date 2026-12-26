from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingDryRunProblem")


@_attrs_define
class OnboardingDryRunProblem:
    """
    Attributes:
        row (int | Unset): 1-based.
        dev_eui (None | str | Unset):
        error (str | Unset):
    """

    row: int | Unset = UNSET
    dev_eui: None | str | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        row = self.row

        dev_eui: None | str | Unset
        if isinstance(self.dev_eui, Unset):
            dev_eui = UNSET
        else:
            dev_eui = self.dev_eui

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if row is not UNSET:
            field_dict["row"] = row
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        row = d.pop("row", UNSET)

        def _parse_dev_eui(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dev_eui = _parse_dev_eui(d.pop("devEui", UNSET))

        error = d.pop("error", UNSET)

        onboarding_dry_run_problem = cls(
            row=row,
            dev_eui=dev_eui,
            error=error,
        )

        onboarding_dry_run_problem.additional_properties = d
        return onboarding_dry_run_problem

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

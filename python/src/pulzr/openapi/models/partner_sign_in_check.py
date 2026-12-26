from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_sign_in_check_step import PartnerSignInCheckStep


T = TypeVar("T", bound="PartnerSignInCheck")


@_attrs_define
class PartnerSignInCheck:
    """
    Attributes:
        ok (bool | Unset):
        steps (list[PartnerSignInCheckStep] | Unset):
    """

    ok: bool | Unset = UNSET
    steps: list[PartnerSignInCheckStep] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ok is not UNSET:
            field_dict["ok"] = ok
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_sign_in_check_step import PartnerSignInCheckStep  # noqa: PLC0415

        d = dict(src_dict)
        ok = d.pop("ok", UNSET)

        _steps = d.pop("steps", UNSET)
        steps: list[PartnerSignInCheckStep] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = PartnerSignInCheckStep.from_dict(steps_item_data)

                steps.append(steps_item)

        partner_sign_in_check = cls(
            ok=ok,
            steps=steps,
        )

        partner_sign_in_check.additional_properties = d
        return partner_sign_in_check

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

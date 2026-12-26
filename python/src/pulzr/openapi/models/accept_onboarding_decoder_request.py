from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.accept_onboarding_decoder_request_field_schema import (
        AcceptOnboardingDecoderRequestFieldSchema,
    )
    from ..models.lorawan_settings import LorawanSettings


T = TypeVar("T", bound="AcceptOnboardingDecoderRequest")


@_attrs_define
class AcceptOnboardingDecoderRequest:
    """
    Attributes:
        lorawan (LorawanSettings | Unset): Device profile settings. Unknown keys are dropped.
        field_schema (AcceptOnboardingDecoderRequestFieldSchema | Unset):
    """

    lorawan: LorawanSettings | Unset = UNSET
    field_schema: AcceptOnboardingDecoderRequestFieldSchema | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lorawan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lorawan, Unset):
            lorawan = self.lorawan.to_dict()

        field_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_schema, Unset):
            field_schema = self.field_schema.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lorawan is not UNSET:
            field_dict["lorawan"] = lorawan
        if field_schema is not UNSET:
            field_dict["fieldSchema"] = field_schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.accept_onboarding_decoder_request_field_schema import (
            AcceptOnboardingDecoderRequestFieldSchema,  # noqa: PLC0415
        )
        from ..models.lorawan_settings import LorawanSettings  # noqa: PLC0415

        d = dict(src_dict)
        _lorawan = d.pop("lorawan", UNSET)
        lorawan: LorawanSettings | Unset
        if isinstance(_lorawan, Unset):
            lorawan = UNSET
        else:
            lorawan = LorawanSettings.from_dict(_lorawan)

        _field_schema = d.pop("fieldSchema", UNSET)
        field_schema: AcceptOnboardingDecoderRequestFieldSchema | Unset
        if isinstance(_field_schema, Unset):
            field_schema = UNSET
        else:
            field_schema = AcceptOnboardingDecoderRequestFieldSchema.from_dict(
                _field_schema
            )

        accept_onboarding_decoder_request = cls(
            lorawan=lorawan,
            field_schema=field_schema,
        )

        accept_onboarding_decoder_request.additional_properties = d
        return accept_onboarding_decoder_request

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

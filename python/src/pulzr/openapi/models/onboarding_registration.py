from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.onboarding_registration_result_item import (
        OnboardingRegistrationResultItem,
    )
    from ..models.onboarding_session import OnboardingSession


T = TypeVar("T", bound="OnboardingRegistration")


@_attrs_define
class OnboardingRegistration:
    """
    Attributes:
        result (list[OnboardingRegistrationResultItem]):
        session (OnboardingSession):
    """

    result: list[OnboardingRegistrationResultItem]
    session: OnboardingSession
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        session = self.session.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "session": session,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_registration_result_item import (
            OnboardingRegistrationResultItem,  # noqa: PLC0415
        )
        from ..models.onboarding_session import OnboardingSession  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = OnboardingRegistrationResultItem.from_dict(result_item_data)

            result.append(result_item)

        session = OnboardingSession.from_dict(d.pop("session"))

        onboarding_registration = cls(
            result=result,
            session=session,
        )

        onboarding_registration.additional_properties = d
        return onboarding_registration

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

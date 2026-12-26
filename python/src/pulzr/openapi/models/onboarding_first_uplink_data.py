from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_1 import Device1


T = TypeVar("T", bound="OnboardingFirstUplinkData")


@_attrs_define
class OnboardingFirstUplinkData:
    """
    Attributes:
        device (Device1):
        session (str): The onboarding session id.
        seconds_to_first_uplink (float | None):
    """

    device: Device1
    session: str
    seconds_to_first_uplink: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device.to_dict()

        session = self.session

        seconds_to_first_uplink: float | None
        seconds_to_first_uplink = self.seconds_to_first_uplink

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "session": session,
                "secondsToFirstUplink": seconds_to_first_uplink,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_1 import Device1  # noqa: PLC0415

        d = dict(src_dict)
        device = Device1.from_dict(d.pop("device"))

        session = d.pop("session")

        def _parse_seconds_to_first_uplink(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        seconds_to_first_uplink = _parse_seconds_to_first_uplink(
            d.pop("secondsToFirstUplink")
        )

        onboarding_first_uplink_data = cls(
            device=device,
            session=session,
            seconds_to_first_uplink=seconds_to_first_uplink,
        )

        onboarding_first_uplink_data.additional_properties = d
        return onboarding_first_uplink_data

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

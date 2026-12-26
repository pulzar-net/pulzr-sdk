from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.price_list_hardware import PriceListHardware
    from ..models.price_list_plan import PriceListPlan


T = TypeVar("T", bound="PriceList")


@_attrs_define
class PriceList:
    """
    Attributes:
        plans (list[PriceListPlan]):
        hardware (PriceListHardware): The shop's catalog (shop.pulzr.net), prices in dollars as decimal strings.
    """

    plans: list[PriceListPlan]
    hardware: PriceListHardware
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plans = []
        for plans_item_data in self.plans:
            plans_item = plans_item_data.to_dict()
            plans.append(plans_item)

        hardware = self.hardware.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "plans": plans,
                "hardware": hardware,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price_list_hardware import PriceListHardware  # noqa: PLC0415
        from ..models.price_list_plan import PriceListPlan  # noqa: PLC0415

        d = dict(src_dict)
        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = PriceListPlan.from_dict(plans_item_data)

            plans.append(plans_item)

        hardware = PriceListHardware.from_dict(d.pop("hardware"))

        price_list = cls(
            plans=plans,
            hardware=hardware,
        )

        price_list.additional_properties = d
        return price_list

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

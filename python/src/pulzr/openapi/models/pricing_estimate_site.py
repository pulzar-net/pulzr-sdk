from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_gateway_line import PricingGatewayLine


T = TypeVar("T", bound="PricingEstimateSite")


@_attrs_define
class PricingEstimateSite:
    """
    Attributes:
        name (str | Unset):
        backhaul (str | Unset):
        sims (int | Unset):
        gateways (list[PricingGatewayLine] | Unset):
    """

    name: str | Unset = UNSET
    backhaul: str | Unset = UNSET
    sims: int | Unset = UNSET
    gateways: list[PricingGatewayLine] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        backhaul = self.backhaul

        sims = self.sims

        gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = []
            for gateways_item_data in self.gateways:
                gateways_item = gateways_item_data.to_dict()
                gateways.append(gateways_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if backhaul is not UNSET:
            field_dict["backhaul"] = backhaul
        if sims is not UNSET:
            field_dict["sims"] = sims
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_gateway_line import PricingGatewayLine  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        backhaul = d.pop("backhaul", UNSET)

        sims = d.pop("sims", UNSET)

        _gateways = d.pop("gateways", UNSET)
        gateways: list[PricingGatewayLine] | Unset = UNSET
        if _gateways is not UNSET:
            gateways = []
            for gateways_item_data in _gateways:
                gateways_item = PricingGatewayLine.from_dict(gateways_item_data)

                gateways.append(gateways_item)

        pricing_estimate_site = cls(
            name=name,
            backhaul=backhaul,
            sims=sims,
            gateways=gateways,
        )

        pricing_estimate_site.additional_properties = d
        return pricing_estimate_site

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

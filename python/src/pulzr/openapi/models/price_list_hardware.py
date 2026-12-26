from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price_list_hardware_product import PriceListHardwareProduct
    from ..models.price_list_hardware_setup_fees import PriceListHardwareSetupFees
    from ..models.price_list_hardware_sim import PriceListHardwareSim


T = TypeVar("T", bound="PriceListHardware")


@_attrs_define
class PriceListHardware:
    """The shop's catalog (shop.pulzr.net), prices in dollars as decimal strings.

    Attributes:
        currency (str | Unset):
        products (list[PriceListHardwareProduct] | Unset):
        setup_fees (PriceListHardwareSetupFees | Unset):
        sim (PriceListHardwareSim | Unset):
    """

    currency: str | Unset = UNSET
    products: list[PriceListHardwareProduct] | Unset = UNSET
    setup_fees: PriceListHardwareSetupFees | Unset = UNSET
    sim: PriceListHardwareSim | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = []
            for products_item_data in self.products:
                products_item = products_item_data.to_dict()
                products.append(products_item)

        setup_fees: dict[str, Any] | Unset = UNSET
        if not isinstance(self.setup_fees, Unset):
            setup_fees = self.setup_fees.to_dict()

        sim: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sim, Unset):
            sim = self.sim.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if products is not UNSET:
            field_dict["products"] = products
        if setup_fees is not UNSET:
            field_dict["setupFees"] = setup_fees
        if sim is not UNSET:
            field_dict["sim"] = sim

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price_list_hardware_product import PriceListHardwareProduct  # noqa: PLC0415
        from ..models.price_list_hardware_setup_fees import PriceListHardwareSetupFees  # noqa: PLC0415
        from ..models.price_list_hardware_sim import PriceListHardwareSim  # noqa: PLC0415

        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        _products = d.pop("products", UNSET)
        products: list[PriceListHardwareProduct] | Unset = UNSET
        if _products is not UNSET:
            products = []
            for products_item_data in _products:
                products_item = PriceListHardwareProduct.from_dict(products_item_data)

                products.append(products_item)

        _setup_fees = d.pop("setupFees", UNSET)
        setup_fees: PriceListHardwareSetupFees | Unset
        if isinstance(_setup_fees, Unset):
            setup_fees = UNSET
        else:
            setup_fees = PriceListHardwareSetupFees.from_dict(_setup_fees)

        _sim = d.pop("sim", UNSET)
        sim: PriceListHardwareSim | Unset
        if isinstance(_sim, Unset):
            sim = UNSET
        else:
            sim = PriceListHardwareSim.from_dict(_sim)

        price_list_hardware = cls(
            currency=currency,
            products=products,
            setup_fees=setup_fees,
            sim=sim,
        )

        price_list_hardware.additional_properties = d
        return price_list_hardware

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

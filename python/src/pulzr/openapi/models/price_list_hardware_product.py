from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PriceListHardwareProduct")


@_attrs_define
class PriceListHardwareProduct:
    """
    Attributes:
        id (str | Unset):
        model (None | str | Unset):
        name (str | Unset):
        family (None | str | Unset):
        cellular (bool | Unset):
        setup (None | str | Unset): Key into setupFees.
        summary (None | str | Unset):
        datasheet (None | str | Unset):
        lead_time (None | str | Unset):
        price (None | str | Unset): The lowest price on sale, null when none is.
    """

    id: str | Unset = UNSET
    model: None | str | Unset = UNSET
    name: str | Unset = UNSET
    family: None | str | Unset = UNSET
    cellular: bool | Unset = UNSET
    setup: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    datasheet: None | str | Unset = UNSET
    lead_time: None | str | Unset = UNSET
    price: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        name = self.name

        family: None | str | Unset
        if isinstance(self.family, Unset):
            family = UNSET
        else:
            family = self.family

        cellular = self.cellular

        setup: None | str | Unset
        if isinstance(self.setup, Unset):
            setup = UNSET
        else:
            setup = self.setup

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        datasheet: None | str | Unset
        if isinstance(self.datasheet, Unset):
            datasheet = UNSET
        else:
            datasheet = self.datasheet

        lead_time: None | str | Unset
        if isinstance(self.lead_time, Unset):
            lead_time = UNSET
        else:
            lead_time = self.lead_time

        price: None | str | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if model is not UNSET:
            field_dict["model"] = model
        if name is not UNSET:
            field_dict["name"] = name
        if family is not UNSET:
            field_dict["family"] = family
        if cellular is not UNSET:
            field_dict["cellular"] = cellular
        if setup is not UNSET:
            field_dict["setup"] = setup
        if summary is not UNSET:
            field_dict["summary"] = summary
        if datasheet is not UNSET:
            field_dict["datasheet"] = datasheet
        if lead_time is not UNSET:
            field_dict["leadTime"] = lead_time
        if price is not UNSET:
            field_dict["price"] = price

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        name = d.pop("name", UNSET)

        def _parse_family(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        family = _parse_family(d.pop("family", UNSET))

        cellular = d.pop("cellular", UNSET)

        def _parse_setup(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup = _parse_setup(d.pop("setup", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        def _parse_datasheet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datasheet = _parse_datasheet(d.pop("datasheet", UNSET))

        def _parse_lead_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lead_time = _parse_lead_time(d.pop("leadTime", UNSET))

        def _parse_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        price_list_hardware_product = cls(
            id=id,
            model=model,
            name=name,
            family=family,
            cellular=cellular,
            setup=setup,
            summary=summary,
            datasheet=datasheet,
            lead_time=lead_time,
            price=price,
        )

        price_list_hardware_product.additional_properties = d
        return price_list_hardware_product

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

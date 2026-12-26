from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_ip_device_firmware_response_offers_item import (
        ListIpDeviceFirmwareResponseOffersItem,
    )
    from ..models.list_ip_device_firmware_response_ota_type_0 import (
        ListIpDeviceFirmwareResponseOtaType0,
    )


T = TypeVar("T", bound="ListIpDeviceFirmwareResponse")


@_attrs_define
class ListIpDeviceFirmwareResponse:
    """
    Attributes:
        firmware (None | str | Unset):
        ota (ListIpDeviceFirmwareResponseOtaType0 | None | Unset): The device's state.ota as it last reported it.
        offers (list[ListIpDeviceFirmwareResponseOffersItem] | Unset):
    """

    firmware: None | str | Unset = UNSET
    ota: ListIpDeviceFirmwareResponseOtaType0 | None | Unset = UNSET
    offers: list[ListIpDeviceFirmwareResponseOffersItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_ip_device_firmware_response_ota_type_0 import (
            ListIpDeviceFirmwareResponseOtaType0,  # noqa: PLC0415
        )

        firmware: None | str | Unset
        if isinstance(self.firmware, Unset):
            firmware = UNSET
        else:
            firmware = self.firmware

        ota: dict[str, Any] | None | Unset
        if isinstance(self.ota, Unset):
            ota = UNSET
        elif isinstance(self.ota, ListIpDeviceFirmwareResponseOtaType0):
            ota = self.ota.to_dict()
        else:
            ota = self.ota

        offers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.offers, Unset):
            offers = []
            for offers_item_data in self.offers:
                offers_item = offers_item_data.to_dict()
                offers.append(offers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if ota is not UNSET:
            field_dict["ota"] = ota
        if offers is not UNSET:
            field_dict["offers"] = offers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_ip_device_firmware_response_offers_item import (
            ListIpDeviceFirmwareResponseOffersItem,  # noqa: PLC0415
        )
        from ..models.list_ip_device_firmware_response_ota_type_0 import (
            ListIpDeviceFirmwareResponseOtaType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_firmware(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        firmware = _parse_firmware(d.pop("firmware", UNSET))

        def _parse_ota(
            data: object,
        ) -> ListIpDeviceFirmwareResponseOtaType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ota_type_0 = ListIpDeviceFirmwareResponseOtaType0.from_dict(data)

                return ota_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListIpDeviceFirmwareResponseOtaType0 | None | Unset, data)

        ota = _parse_ota(d.pop("ota", UNSET))

        _offers = d.pop("offers", UNSET)
        offers: list[ListIpDeviceFirmwareResponseOffersItem] | Unset = UNSET
        if _offers is not UNSET:
            offers = []
            for offers_item_data in _offers:
                offers_item = ListIpDeviceFirmwareResponseOffersItem.from_dict(
                    offers_item_data
                )

                offers.append(offers_item)

        list_ip_device_firmware_response = cls(
            firmware=firmware,
            ota=ota,
            offers=offers,
        )

        list_ip_device_firmware_response.additional_properties = d
        return list_ip_device_firmware_response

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

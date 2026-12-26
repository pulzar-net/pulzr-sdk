from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_gateway_firmware_response_available_type_0 import (
        GetGatewayFirmwareResponseAvailableType0,
    )
    from ..models.get_gateway_firmware_response_update_type_0 import (
        GetGatewayFirmwareResponseUpdateType0,
    )


T = TypeVar("T", bound="GetGatewayFirmwareResponse")


@_attrs_define
class GetGatewayFirmwareResponse:
    """
    Attributes:
        parkezeos (bool | Unset):
        board (str | Unset):
        current (str | Unset):
        available (GetGatewayFirmwareResponseAvailableType0 | None | Unset):
        path (None | str | Unset):
        metered (bool | None | Unset):
        update (GetGatewayFirmwareResponseUpdateType0 | None | Unset):
    """

    parkezeos: bool | Unset = UNSET
    board: str | Unset = UNSET
    current: str | Unset = UNSET
    available: GetGatewayFirmwareResponseAvailableType0 | None | Unset = UNSET
    path: None | str | Unset = UNSET
    metered: bool | None | Unset = UNSET
    update: GetGatewayFirmwareResponseUpdateType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_gateway_firmware_response_available_type_0 import (
            GetGatewayFirmwareResponseAvailableType0,  # noqa: PLC0415
        )
        from ..models.get_gateway_firmware_response_update_type_0 import (
            GetGatewayFirmwareResponseUpdateType0,  # noqa: PLC0415
        )

        parkezeos = self.parkezeos

        board = self.board

        current = self.current

        available: dict[str, Any] | None | Unset
        if isinstance(self.available, Unset):
            available = UNSET
        elif isinstance(self.available, GetGatewayFirmwareResponseAvailableType0):
            available = self.available.to_dict()
        else:
            available = self.available

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        metered: bool | None | Unset
        if isinstance(self.metered, Unset):
            metered = UNSET
        else:
            metered = self.metered

        update: dict[str, Any] | None | Unset
        if isinstance(self.update, Unset):
            update = UNSET
        elif isinstance(self.update, GetGatewayFirmwareResponseUpdateType0):
            update = self.update.to_dict()
        else:
            update = self.update

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if parkezeos is not UNSET:
            field_dict["parkezeos"] = parkezeos
        if board is not UNSET:
            field_dict["board"] = board
        if current is not UNSET:
            field_dict["current"] = current
        if available is not UNSET:
            field_dict["available"] = available
        if path is not UNSET:
            field_dict["path"] = path
        if metered is not UNSET:
            field_dict["metered"] = metered
        if update is not UNSET:
            field_dict["update"] = update

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_firmware_response_available_type_0 import (
            GetGatewayFirmwareResponseAvailableType0,  # noqa: PLC0415
        )
        from ..models.get_gateway_firmware_response_update_type_0 import (
            GetGatewayFirmwareResponseUpdateType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        parkezeos = d.pop("parkezeos", UNSET)

        board = d.pop("board", UNSET)

        current = d.pop("current", UNSET)

        def _parse_available(
            data: object,
        ) -> GetGatewayFirmwareResponseAvailableType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                available_type_0 = GetGatewayFirmwareResponseAvailableType0.from_dict(
                    data
                )

                return available_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetGatewayFirmwareResponseAvailableType0 | None | Unset, data)

        available = _parse_available(d.pop("available", UNSET))

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        def _parse_metered(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        metered = _parse_metered(d.pop("metered", UNSET))

        def _parse_update(
            data: object,
        ) -> GetGatewayFirmwareResponseUpdateType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                update_type_0 = GetGatewayFirmwareResponseUpdateType0.from_dict(data)

                return update_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetGatewayFirmwareResponseUpdateType0 | None | Unset, data)

        update = _parse_update(d.pop("update", UNSET))

        get_gateway_firmware_response = cls(
            parkezeos=parkezeos,
            board=board,
            current=current,
            available=available,
            path=path,
            metered=metered,
            update=update,
        )

        get_gateway_firmware_response.additional_properties = d
        return get_gateway_firmware_response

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

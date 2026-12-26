from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_type_create_decoder import (
    DeviceTypeCreateDecoder,
    check_device_type_create_decoder,
)
from ..models.device_type_create_transport import (
    DeviceTypeCreateTransport,
    check_device_type_create_transport,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_type_create_field_schema import DeviceTypeCreateFieldSchema
    from ..models.display_config import DisplayConfig
    from ..models.occupancy_rule import OccupancyRule


T = TypeVar("T", bound="DeviceTypeCreate")


@_attrs_define
class DeviceTypeCreate:
    """
    Attributes:
        vendor (str):
        model (str):
        description (str | Unset):
        transport (DeviceTypeCreateTransport | Unset):  Default: 'lorawan'.
        decoder (DeviceTypeCreateDecoder | Unset): A format is LoRaWAN only, and its decoder is the type's first
            revision. Default: 'javascript'.
        field_schema (DeviceTypeCreateFieldSchema | Unset):
        occupancy (OccupancyRule | Unset): Which decoded field means occupied. Either `equals`, or the
            `occupied`/`vacant` lists; a value in neither list is unknown.
        display (DisplayConfig | Unset): How a device page draws the fields. Nothing here changes a value.
    """

    vendor: str
    model: str
    description: str | Unset = UNSET
    transport: DeviceTypeCreateTransport | Unset = "lorawan"
    decoder: DeviceTypeCreateDecoder | Unset = "javascript"
    field_schema: DeviceTypeCreateFieldSchema | Unset = UNSET
    occupancy: OccupancyRule | Unset = UNSET
    display: DisplayConfig | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vendor = self.vendor

        model = self.model

        description = self.description

        transport: str | Unset = UNSET
        if not isinstance(self.transport, Unset):
            transport = self.transport

        decoder: str | Unset = UNSET
        if not isinstance(self.decoder, Unset):
            decoder = self.decoder

        field_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_schema, Unset):
            field_schema = self.field_schema.to_dict()

        occupancy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.occupancy, Unset):
            occupancy = self.occupancy.to_dict()

        display: dict[str, Any] | Unset = UNSET
        if not isinstance(self.display, Unset):
            display = self.display.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
                "model": model,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if transport is not UNSET:
            field_dict["transport"] = transport
        if decoder is not UNSET:
            field_dict["decoder"] = decoder
        if field_schema is not UNSET:
            field_dict["fieldSchema"] = field_schema
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if display is not UNSET:
            field_dict["display"] = display

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_type_create_field_schema import DeviceTypeCreateFieldSchema  # noqa: PLC0415
        from ..models.display_config import DisplayConfig  # noqa: PLC0415
        from ..models.occupancy_rule import OccupancyRule  # noqa: PLC0415

        d = dict(src_dict)
        vendor = d.pop("vendor")

        model = d.pop("model")

        description = d.pop("description", UNSET)

        _transport = d.pop("transport", UNSET)
        transport: DeviceTypeCreateTransport | Unset
        if isinstance(_transport, Unset):
            transport = UNSET
        else:
            transport = check_device_type_create_transport(_transport)

        _decoder = d.pop("decoder", UNSET)
        decoder: DeviceTypeCreateDecoder | Unset
        if isinstance(_decoder, Unset):
            decoder = UNSET
        else:
            decoder = check_device_type_create_decoder(_decoder)

        _field_schema = d.pop("fieldSchema", UNSET)
        field_schema: DeviceTypeCreateFieldSchema | Unset
        if isinstance(_field_schema, Unset):
            field_schema = UNSET
        else:
            field_schema = DeviceTypeCreateFieldSchema.from_dict(_field_schema)

        _occupancy = d.pop("occupancy", UNSET)
        occupancy: OccupancyRule | Unset
        if isinstance(_occupancy, Unset):
            occupancy = UNSET
        else:
            occupancy = OccupancyRule.from_dict(_occupancy)

        _display = d.pop("display", UNSET)
        display: DisplayConfig | Unset
        if isinstance(_display, Unset):
            display = UNSET
        else:
            display = DisplayConfig.from_dict(_display)

        device_type_create = cls(
            vendor=vendor,
            model=model,
            description=description,
            transport=transport,
            decoder=decoder,
            field_schema=field_schema,
            occupancy=occupancy,
            display=display,
        )

        device_type_create.additional_properties = d
        return device_type_create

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

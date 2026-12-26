from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_type_patch_decoder import (
    DeviceTypePatchDecoder,
    check_device_type_patch_decoder,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ble_emit import BleEmit
    from ..models.device_type_patch_ble_config_type_0 import (
        DeviceTypePatchBleConfigType0,
    )
    from ..models.device_type_patch_commands_item import DeviceTypePatchCommandsItem
    from ..models.device_type_patch_config_schema_type_0 import (
        DeviceTypePatchConfigSchemaType0,
    )
    from ..models.device_type_patch_field_schema import DeviceTypePatchFieldSchema
    from ..models.display_config import DisplayConfig
    from ..models.occupancy_rule import OccupancyRule
    from ..models.value_aliases import ValueAliases


T = TypeVar("T", bound="DeviceTypePatch")


@_attrs_define
class DeviceTypePatch:
    """
    Attributes:
        vendor (str | Unset):
        model (str | Unset):
        description (str | Unset):
        decoder (DeviceTypePatchDecoder | Unset): Choosing a format commits its decoder and learns `fieldSchema` from
            recent uplinks unless one is sent. Choosing `javascript` commits nothing. Neither deploys.
        field_schema (DeviceTypePatchFieldSchema | Unset):
        occupancy (None | OccupancyRule | Unset):
        display (DisplayConfig | Unset): How a device page draws the fields. Nothing here changes a value.
        config_schema (DeviceTypePatchConfigSchemaType0 | None | Unset):
        commands (list[DeviceTypePatchCommandsItem] | Unset):
        ble_emit (BleEmit | None | Unset):
        ble_config (DeviceTypePatchBleConfigType0 | None | Unset):
        relays_ble (bool | Unset): True only for a LoRaWAN type. Refused (409) to turn off while a device of the type
            has a paired list.
        value_aliases (None | Unset | ValueAliases): Replaces the whole document; `null` or `{}` clears it.
    """

    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    description: str | Unset = UNSET
    decoder: DeviceTypePatchDecoder | Unset = UNSET
    field_schema: DeviceTypePatchFieldSchema | Unset = UNSET
    occupancy: None | OccupancyRule | Unset = UNSET
    display: DisplayConfig | Unset = UNSET
    config_schema: DeviceTypePatchConfigSchemaType0 | None | Unset = UNSET
    commands: list[DeviceTypePatchCommandsItem] | Unset = UNSET
    ble_emit: BleEmit | None | Unset = UNSET
    ble_config: DeviceTypePatchBleConfigType0 | None | Unset = UNSET
    relays_ble: bool | Unset = UNSET
    value_aliases: None | Unset | ValueAliases = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ble_emit import BleEmit  # noqa: PLC0415
        from ..models.device_type_patch_ble_config_type_0 import (
            DeviceTypePatchBleConfigType0,  # noqa: PLC0415
        )
        from ..models.device_type_patch_config_schema_type_0 import (
            DeviceTypePatchConfigSchemaType0,  # noqa: PLC0415
        )
        from ..models.occupancy_rule import OccupancyRule  # noqa: PLC0415
        from ..models.value_aliases import ValueAliases  # noqa: PLC0415

        vendor = self.vendor

        model = self.model

        description = self.description

        decoder: str | Unset = UNSET
        if not isinstance(self.decoder, Unset):
            decoder = self.decoder

        field_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_schema, Unset):
            field_schema = self.field_schema.to_dict()

        occupancy: dict[str, Any] | None | Unset
        if isinstance(self.occupancy, Unset):
            occupancy = UNSET
        elif isinstance(self.occupancy, OccupancyRule):
            occupancy = self.occupancy.to_dict()
        else:
            occupancy = self.occupancy

        display: dict[str, Any] | Unset = UNSET
        if not isinstance(self.display, Unset):
            display = self.display.to_dict()

        config_schema: dict[str, Any] | None | Unset
        if isinstance(self.config_schema, Unset):
            config_schema = UNSET
        elif isinstance(self.config_schema, DeviceTypePatchConfigSchemaType0):
            config_schema = self.config_schema.to_dict()
        else:
            config_schema = self.config_schema

        commands: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.commands, Unset):
            commands = []
            for commands_item_data in self.commands:
                commands_item = commands_item_data.to_dict()
                commands.append(commands_item)

        ble_emit: dict[str, Any] | None | Unset
        if isinstance(self.ble_emit, Unset):
            ble_emit = UNSET
        elif isinstance(self.ble_emit, BleEmit):
            ble_emit = self.ble_emit.to_dict()
        else:
            ble_emit = self.ble_emit

        ble_config: dict[str, Any] | None | Unset
        if isinstance(self.ble_config, Unset):
            ble_config = UNSET
        elif isinstance(self.ble_config, DeviceTypePatchBleConfigType0):
            ble_config = self.ble_config.to_dict()
        else:
            ble_config = self.ble_config

        relays_ble = self.relays_ble

        value_aliases: dict[str, Any] | None | Unset
        if isinstance(self.value_aliases, Unset):
            value_aliases = UNSET
        elif isinstance(self.value_aliases, ValueAliases):
            value_aliases = self.value_aliases.to_dict()
        else:
            value_aliases = self.value_aliases

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if description is not UNSET:
            field_dict["description"] = description
        if decoder is not UNSET:
            field_dict["decoder"] = decoder
        if field_schema is not UNSET:
            field_dict["fieldSchema"] = field_schema
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if display is not UNSET:
            field_dict["display"] = display
        if config_schema is not UNSET:
            field_dict["configSchema"] = config_schema
        if commands is not UNSET:
            field_dict["commands"] = commands
        if ble_emit is not UNSET:
            field_dict["bleEmit"] = ble_emit
        if ble_config is not UNSET:
            field_dict["bleConfig"] = ble_config
        if relays_ble is not UNSET:
            field_dict["relaysBle"] = relays_ble
        if value_aliases is not UNSET:
            field_dict["valueAliases"] = value_aliases

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ble_emit import BleEmit  # noqa: PLC0415
        from ..models.device_type_patch_ble_config_type_0 import (
            DeviceTypePatchBleConfigType0,  # noqa: PLC0415
        )
        from ..models.device_type_patch_commands_item import DeviceTypePatchCommandsItem  # noqa: PLC0415
        from ..models.device_type_patch_config_schema_type_0 import (
            DeviceTypePatchConfigSchemaType0,  # noqa: PLC0415
        )
        from ..models.device_type_patch_field_schema import DeviceTypePatchFieldSchema  # noqa: PLC0415
        from ..models.display_config import DisplayConfig  # noqa: PLC0415
        from ..models.occupancy_rule import OccupancyRule  # noqa: PLC0415
        from ..models.value_aliases import ValueAliases  # noqa: PLC0415

        d = dict(src_dict)
        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        description = d.pop("description", UNSET)

        _decoder = d.pop("decoder", UNSET)
        decoder: DeviceTypePatchDecoder | Unset
        if isinstance(_decoder, Unset):
            decoder = UNSET
        else:
            decoder = check_device_type_patch_decoder(_decoder)

        _field_schema = d.pop("fieldSchema", UNSET)
        field_schema: DeviceTypePatchFieldSchema | Unset
        if isinstance(_field_schema, Unset):
            field_schema = UNSET
        else:
            field_schema = DeviceTypePatchFieldSchema.from_dict(_field_schema)

        def _parse_occupancy(data: object) -> None | OccupancyRule | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                occupancy_type_0 = OccupancyRule.from_dict(data)

                return occupancy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OccupancyRule | Unset, data)

        occupancy = _parse_occupancy(d.pop("occupancy", UNSET))

        _display = d.pop("display", UNSET)
        display: DisplayConfig | Unset
        if isinstance(_display, Unset):
            display = UNSET
        else:
            display = DisplayConfig.from_dict(_display)

        def _parse_config_schema(
            data: object,
        ) -> DeviceTypePatchConfigSchemaType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_schema_type_0 = DeviceTypePatchConfigSchemaType0.from_dict(data)

                return config_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceTypePatchConfigSchemaType0 | None | Unset, data)

        config_schema = _parse_config_schema(d.pop("configSchema", UNSET))

        _commands = d.pop("commands", UNSET)
        commands: list[DeviceTypePatchCommandsItem] | Unset = UNSET
        if _commands is not UNSET:
            commands = []
            for commands_item_data in _commands:
                commands_item = DeviceTypePatchCommandsItem.from_dict(
                    commands_item_data
                )

                commands.append(commands_item)

        def _parse_ble_emit(data: object) -> BleEmit | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ble_emit_type_0 = BleEmit.from_dict(data)

                return ble_emit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BleEmit | None | Unset, data)

        ble_emit = _parse_ble_emit(d.pop("bleEmit", UNSET))

        def _parse_ble_config(
            data: object,
        ) -> DeviceTypePatchBleConfigType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ble_config_type_0 = DeviceTypePatchBleConfigType0.from_dict(data)

                return ble_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceTypePatchBleConfigType0 | None | Unset, data)

        ble_config = _parse_ble_config(d.pop("bleConfig", UNSET))

        relays_ble = d.pop("relaysBle", UNSET)

        def _parse_value_aliases(data: object) -> None | Unset | ValueAliases:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_aliases_type_0 = ValueAliases.from_dict(data)

                return value_aliases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | ValueAliases, data)

        value_aliases = _parse_value_aliases(d.pop("valueAliases", UNSET))

        device_type_patch = cls(
            vendor=vendor,
            model=model,
            description=description,
            decoder=decoder,
            field_schema=field_schema,
            occupancy=occupancy,
            display=display,
            config_schema=config_schema,
            commands=commands,
            ble_emit=ble_emit,
            ble_config=ble_config,
            relays_ble=relays_ble,
            value_aliases=value_aliases,
        )

        device_type_patch.additional_properties = d
        return device_type_patch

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

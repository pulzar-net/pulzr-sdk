from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.learn_device_type_fields_response_access import (
    LearnDeviceTypeFieldsResponseAccess,
    check_learn_device_type_fields_response_access,
)
from ..models.learn_device_type_fields_response_decoder import (
    LearnDeviceTypeFieldsResponseDecoder,
    check_learn_device_type_fields_response_decoder,
)
from ..models.learn_device_type_fields_response_transport import (
    LearnDeviceTypeFieldsResponseTransport,
    check_learn_device_type_fields_response_transport,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ble_emit import BleEmit
    from ..models.device_type_owner import DeviceTypeOwner
    from ..models.display_config import DisplayConfig
    from ..models.learn_device_type_fields_response_ble_config_type_0 import (
        LearnDeviceTypeFieldsResponseBleConfigType0,
    )
    from ..models.learn_device_type_fields_response_commands_item import (
        LearnDeviceTypeFieldsResponseCommandsItem,
    )
    from ..models.learn_device_type_fields_response_config_schema_type_0 import (
        LearnDeviceTypeFieldsResponseConfigSchemaType0,
    )
    from ..models.learn_device_type_fields_response_field_schema import (
        LearnDeviceTypeFieldsResponseFieldSchema,
    )
    from ..models.occupancy_rule import OccupancyRule
    from ..models.repository_origin import RepositoryOrigin
    from ..models.value_aliases import ValueAliases


T = TypeVar("T", bound="LearnDeviceTypeFieldsResponse")


@_attrs_define
class LearnDeviceTypeFieldsResponse:
    """
    Attributes:
        id (UUID):
        vendor (str):
        model (str):
        description (None | str):
        field_schema (LearnDeviceTypeFieldsResponseFieldSchema):
        occupancy (None | OccupancyRule):
        display (DisplayConfig): How a device page draws the fields. Nothing here changes a value.
        config_schema (LearnDeviceTypeFieldsResponseConfigSchemaType0 | None): JSON Schema each device's config document
            must satisfy.
        commands (list[LearnDeviceTypeFieldsResponseCommandsItem]): Commands the type understands, by name.
        transport (LearnDeviceTypeFieldsResponseTransport):
        decoder (LearnDeviceTypeFieldsResponseDecoder): How uplinks become fields. `javascript` is the type's own codec;
            a format is Pulzr's decoder for it, committed to the type's history.
        ble_emit (BleEmit | None):
        ble_config (LearnDeviceTypeFieldsResponseBleConfigType0 | None): BLE only. How a config document reaches the
            device.
        ble_deployed (None | str): BLE only. Short hash of the deployed codec.
        shared (bool): Another organization's, reached by a grant.
        access (LearnDeviceTypeFieldsResponseAccess): What this organization may do with it. Below `read`, nothing about
            its codec is returned.
        owner (DeviceTypeOwner):
        public (bool): Granted to every organization.
        latest (None | str): Short hash of the codec tip, or null with nothing committed or no `read`.
        added (list[str]):
        value_aliases (ValueAliases | Unset): Text values the type's codec has renamed, `{field: {former: current}}`.
            Filters, Explore rows, traffic breakdowns and agent triggers treat a former value as the current one, so a
            condition on either spelling matches uplinks stored with either.
        relays_ble (bool | Unset): LoRaWAN only. Its devices forward their paired Bluetooth sensors' adverts on fPort
            11, which are read as if a gateway had heard them.
        repository (None | RepositoryOrigin | Unset): The Things Network repository device it was adopted from; null for
            a type written here.
        image (None | str | Unset): The type's picture. The repository device's photo or one an admin uploaded is a URL
            on this API (`/api/v1/device-types/images/<sha256>`), WebP, no sign-in needed; one an admin linked is the
            https:// address it was linked to. Null for a type with none.
        image_uploaded (bool | Unset): The picture is one an admin uploaded or linked rather than the repository
            device's photo.
    """

    id: UUID
    vendor: str
    model: str
    description: None | str
    field_schema: LearnDeviceTypeFieldsResponseFieldSchema
    occupancy: None | OccupancyRule
    display: DisplayConfig
    config_schema: LearnDeviceTypeFieldsResponseConfigSchemaType0 | None
    commands: list[LearnDeviceTypeFieldsResponseCommandsItem]
    transport: LearnDeviceTypeFieldsResponseTransport
    decoder: LearnDeviceTypeFieldsResponseDecoder
    ble_emit: BleEmit | None
    ble_config: LearnDeviceTypeFieldsResponseBleConfigType0 | None
    ble_deployed: None | str
    shared: bool
    access: LearnDeviceTypeFieldsResponseAccess
    owner: DeviceTypeOwner
    public: bool
    latest: None | str
    added: list[str]
    value_aliases: ValueAliases | Unset = UNSET
    relays_ble: bool | Unset = UNSET
    repository: None | RepositoryOrigin | Unset = UNSET
    image: None | str | Unset = UNSET
    image_uploaded: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ble_emit import BleEmit  # noqa: PLC0415
        from ..models.learn_device_type_fields_response_ble_config_type_0 import (
            LearnDeviceTypeFieldsResponseBleConfigType0,  # noqa: PLC0415
        )
        from ..models.learn_device_type_fields_response_config_schema_type_0 import (
            LearnDeviceTypeFieldsResponseConfigSchemaType0,  # noqa: PLC0415
        )
        from ..models.occupancy_rule import OccupancyRule  # noqa: PLC0415
        from ..models.repository_origin import RepositoryOrigin  # noqa: PLC0415

        id = str(self.id)

        vendor = self.vendor

        model = self.model

        description: None | str
        description = self.description

        field_schema = self.field_schema.to_dict()

        occupancy: dict[str, Any] | None
        if isinstance(self.occupancy, OccupancyRule):
            occupancy = self.occupancy.to_dict()
        else:
            occupancy = self.occupancy

        display = self.display.to_dict()

        config_schema: dict[str, Any] | None
        if isinstance(
            self.config_schema, LearnDeviceTypeFieldsResponseConfigSchemaType0
        ):
            config_schema = self.config_schema.to_dict()
        else:
            config_schema = self.config_schema

        commands = []
        for commands_item_data in self.commands:
            commands_item = commands_item_data.to_dict()
            commands.append(commands_item)

        transport: str = self.transport

        decoder: str = self.decoder

        ble_emit: dict[str, Any] | None
        if isinstance(self.ble_emit, BleEmit):
            ble_emit = self.ble_emit.to_dict()
        else:
            ble_emit = self.ble_emit

        ble_config: dict[str, Any] | None
        if isinstance(self.ble_config, LearnDeviceTypeFieldsResponseBleConfigType0):
            ble_config = self.ble_config.to_dict()
        else:
            ble_config = self.ble_config

        ble_deployed: None | str
        ble_deployed = self.ble_deployed

        shared = self.shared

        access: str = self.access

        owner = self.owner.to_dict()

        public = self.public

        latest: None | str
        latest = self.latest

        added = self.added

        value_aliases: dict[str, Any] | Unset = UNSET
        if not isinstance(self.value_aliases, Unset):
            value_aliases = self.value_aliases.to_dict()

        relays_ble = self.relays_ble

        repository: dict[str, Any] | None | Unset
        if isinstance(self.repository, Unset):
            repository = UNSET
        elif isinstance(self.repository, RepositoryOrigin):
            repository = self.repository.to_dict()
        else:
            repository = self.repository

        image: None | str | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        image_uploaded = self.image_uploaded

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "vendor": vendor,
                "model": model,
                "description": description,
                "fieldSchema": field_schema,
                "occupancy": occupancy,
                "display": display,
                "configSchema": config_schema,
                "commands": commands,
                "transport": transport,
                "decoder": decoder,
                "bleEmit": ble_emit,
                "bleConfig": ble_config,
                "bleDeployed": ble_deployed,
                "shared": shared,
                "access": access,
                "owner": owner,
                "public": public,
                "latest": latest,
                "added": added,
            }
        )
        if value_aliases is not UNSET:
            field_dict["valueAliases"] = value_aliases
        if relays_ble is not UNSET:
            field_dict["relaysBle"] = relays_ble
        if repository is not UNSET:
            field_dict["repository"] = repository
        if image is not UNSET:
            field_dict["image"] = image
        if image_uploaded is not UNSET:
            field_dict["imageUploaded"] = image_uploaded

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ble_emit import BleEmit  # noqa: PLC0415
        from ..models.device_type_owner import DeviceTypeOwner  # noqa: PLC0415
        from ..models.display_config import DisplayConfig  # noqa: PLC0415
        from ..models.learn_device_type_fields_response_ble_config_type_0 import (
            LearnDeviceTypeFieldsResponseBleConfigType0,  # noqa: PLC0415
        )
        from ..models.learn_device_type_fields_response_commands_item import (
            LearnDeviceTypeFieldsResponseCommandsItem,  # noqa: PLC0415
        )
        from ..models.learn_device_type_fields_response_config_schema_type_0 import (
            LearnDeviceTypeFieldsResponseConfigSchemaType0,  # noqa: PLC0415
        )
        from ..models.learn_device_type_fields_response_field_schema import (
            LearnDeviceTypeFieldsResponseFieldSchema,  # noqa: PLC0415
        )
        from ..models.occupancy_rule import OccupancyRule  # noqa: PLC0415
        from ..models.repository_origin import RepositoryOrigin  # noqa: PLC0415
        from ..models.value_aliases import ValueAliases  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        vendor = d.pop("vendor")

        model = d.pop("model")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        field_schema = LearnDeviceTypeFieldsResponseFieldSchema.from_dict(
            d.pop("fieldSchema")
        )

        def _parse_occupancy(data: object) -> None | OccupancyRule:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                occupancy_type_0 = OccupancyRule.from_dict(data)

                return occupancy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OccupancyRule, data)

        occupancy = _parse_occupancy(d.pop("occupancy"))

        display = DisplayConfig.from_dict(d.pop("display"))

        def _parse_config_schema(
            data: object,
        ) -> LearnDeviceTypeFieldsResponseConfigSchemaType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_schema_type_0 = (
                    LearnDeviceTypeFieldsResponseConfigSchemaType0.from_dict(data)
                )

                return config_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LearnDeviceTypeFieldsResponseConfigSchemaType0 | None, data)

        config_schema = _parse_config_schema(d.pop("configSchema"))

        commands = []
        _commands = d.pop("commands")
        for commands_item_data in _commands:
            commands_item = LearnDeviceTypeFieldsResponseCommandsItem.from_dict(
                commands_item_data
            )

            commands.append(commands_item)

        transport = check_learn_device_type_fields_response_transport(
            d.pop("transport")
        )

        decoder = check_learn_device_type_fields_response_decoder(d.pop("decoder"))

        def _parse_ble_emit(data: object) -> BleEmit | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ble_emit_type_0 = BleEmit.from_dict(data)

                return ble_emit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BleEmit | None, data)

        ble_emit = _parse_ble_emit(d.pop("bleEmit"))

        def _parse_ble_config(
            data: object,
        ) -> LearnDeviceTypeFieldsResponseBleConfigType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ble_config_type_0 = (
                    LearnDeviceTypeFieldsResponseBleConfigType0.from_dict(data)
                )

                return ble_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LearnDeviceTypeFieldsResponseBleConfigType0 | None, data)

        ble_config = _parse_ble_config(d.pop("bleConfig"))

        def _parse_ble_deployed(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ble_deployed = _parse_ble_deployed(d.pop("bleDeployed"))

        shared = d.pop("shared")

        access = check_learn_device_type_fields_response_access(d.pop("access"))

        owner = DeviceTypeOwner.from_dict(d.pop("owner"))

        public = d.pop("public")

        def _parse_latest(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        latest = _parse_latest(d.pop("latest"))

        added = cast(list[str], d.pop("added"))

        _value_aliases = d.pop("valueAliases", UNSET)
        value_aliases: ValueAliases | Unset
        if isinstance(_value_aliases, Unset):
            value_aliases = UNSET
        else:
            value_aliases = ValueAliases.from_dict(_value_aliases)

        relays_ble = d.pop("relaysBle", UNSET)

        def _parse_repository(data: object) -> None | RepositoryOrigin | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                repository_type_0 = RepositoryOrigin.from_dict(data)

                return repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RepositoryOrigin | Unset, data)

        repository = _parse_repository(d.pop("repository", UNSET))

        def _parse_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image = _parse_image(d.pop("image", UNSET))

        image_uploaded = d.pop("imageUploaded", UNSET)

        learn_device_type_fields_response = cls(
            id=id,
            vendor=vendor,
            model=model,
            description=description,
            field_schema=field_schema,
            occupancy=occupancy,
            display=display,
            config_schema=config_schema,
            commands=commands,
            transport=transport,
            decoder=decoder,
            ble_emit=ble_emit,
            ble_config=ble_config,
            ble_deployed=ble_deployed,
            shared=shared,
            access=access,
            owner=owner,
            public=public,
            latest=latest,
            added=added,
            value_aliases=value_aliases,
            relays_ble=relays_ble,
            repository=repository,
            image=image,
            image_uploaded=image_uploaded,
        )

        learn_device_type_fields_response.additional_properties = d
        return learn_device_type_fields_response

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_details import RepositoryDetails
    from ..models.repository_device_example import RepositoryDeviceExample
    from ..models.repository_device_profiles import RepositoryDeviceProfiles


T = TypeVar("T", bound="RepositoryDevice")


@_attrs_define
class RepositoryDevice:
    """
    Attributes:
        vendor (str):
        id (str):
        name (str):
        description (None | str):
        regions (list[str]): The repository's band names, e.g. `US902-928`.
        profiles (RepositoryDeviceProfiles): Band to repository profile id.
        firmware_versions (list[str]):
        codec_id (None | str):
        decoder (None | str): JavaScript, `decodeUplink(input)`.
        examples (list[RepositoryDeviceExample]):
        source (str): Where it came from, for the Apache-2.0 credit.
        model (None | str | Unset): The model code, when the name is something else (a Zigbee device is named by its
            description).
        details (RepositoryDetails | Unset): What the repository says about a device besides its codec. Only the fields
            its file fills are present.
    """

    vendor: str
    id: str
    name: str
    description: None | str
    regions: list[str]
    profiles: RepositoryDeviceProfiles
    firmware_versions: list[str]
    codec_id: None | str
    decoder: None | str
    examples: list[RepositoryDeviceExample]
    source: str
    model: None | str | Unset = UNSET
    details: RepositoryDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vendor = self.vendor

        id = self.id

        name = self.name

        description: None | str
        description = self.description

        regions = self.regions

        profiles = self.profiles.to_dict()

        firmware_versions = self.firmware_versions

        codec_id: None | str
        codec_id = self.codec_id

        decoder: None | str
        decoder = self.decoder

        examples = []
        for examples_item_data in self.examples:
            examples_item = examples_item_data.to_dict()
            examples.append(examples_item)

        source = self.source

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
                "id": id,
                "name": name,
                "description": description,
                "regions": regions,
                "profiles": profiles,
                "firmwareVersions": firmware_versions,
                "codecId": codec_id,
                "decoder": decoder,
                "examples": examples,
                "source": source,
            }
        )
        if model is not UNSET:
            field_dict["model"] = model
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_details import RepositoryDetails  # noqa: PLC0415
        from ..models.repository_device_example import RepositoryDeviceExample  # noqa: PLC0415
        from ..models.repository_device_profiles import RepositoryDeviceProfiles  # noqa: PLC0415

        d = dict(src_dict)
        vendor = d.pop("vendor")

        id = d.pop("id")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        regions = cast(list[str], d.pop("regions"))

        profiles = RepositoryDeviceProfiles.from_dict(d.pop("profiles"))

        firmware_versions = cast(list[str], d.pop("firmwareVersions"))

        def _parse_codec_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        codec_id = _parse_codec_id(d.pop("codecId"))

        def _parse_decoder(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decoder = _parse_decoder(d.pop("decoder"))

        examples = []
        _examples = d.pop("examples")
        for examples_item_data in _examples:
            examples_item = RepositoryDeviceExample.from_dict(examples_item_data)

            examples.append(examples_item)

        source = d.pop("source")

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        _details = d.pop("details", UNSET)
        details: RepositoryDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = RepositoryDetails.from_dict(_details)

        repository_device = cls(
            vendor=vendor,
            id=id,
            name=name,
            description=description,
            regions=regions,
            profiles=profiles,
            firmware_versions=firmware_versions,
            codec_id=codec_id,
            decoder=decoder,
            examples=examples,
            source=source,
            model=model,
            details=details,
        )

        repository_device.additional_properties = d
        return repository_device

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_firmware_images_response_result_item_device_type import (
        ListFirmwareImagesResponseResultItemDeviceType,
    )
    from ..models.list_firmware_images_response_result_item_owner import (
        ListFirmwareImagesResponseResultItemOwner,
    )
    from ..models.list_firmware_images_response_result_item_source import (
        ListFirmwareImagesResponseResultItemSource,
    )


T = TypeVar("T", bound="ListFirmwareImagesResponseResultItem")


@_attrs_define
class ListFirmwareImagesResponseResultItem:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        version (str | Unset):
        filename (str | Unset):
        size_bytes (int | Unset):
        sha256 (str | Unset):
        device_type_id (None | str | Unset):
        device_type (ListFirmwareImagesResponseResultItemDeviceType | None | Unset): The device type the image is built
            for; null only on an image uploaded before a type was required, which is not deployed until one is set.
        uploaded_by (str | Unset):
        uploaded_at (str | Unset):
        source (ListFirmwareImagesResponseResultItemSource | None | Unset): Where an image taken from the type's GitHub
            repository came from; null for an upload.
        owner (ListFirmwareImagesResponseResultItemOwner | None | Unset): The organization that owns this image, when it
            is not this one; null for this organization's own.
        withdrawn_at (None | str | Unset): When its owner withdrew it; no new deployment sends it. Never listed; a
            deployment's own image, read by id, still says so.
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    version: str | Unset = UNSET
    filename: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    sha256: str | Unset = UNSET
    device_type_id: None | str | Unset = UNSET
    device_type: ListFirmwareImagesResponseResultItemDeviceType | None | Unset = UNSET
    uploaded_by: str | Unset = UNSET
    uploaded_at: str | Unset = UNSET
    source: ListFirmwareImagesResponseResultItemSource | None | Unset = UNSET
    owner: ListFirmwareImagesResponseResultItemOwner | None | Unset = UNSET
    withdrawn_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_firmware_images_response_result_item_device_type import (
            ListFirmwareImagesResponseResultItemDeviceType,  # noqa: PLC0415
        )
        from ..models.list_firmware_images_response_result_item_owner import (
            ListFirmwareImagesResponseResultItemOwner,  # noqa: PLC0415
        )
        from ..models.list_firmware_images_response_result_item_source import (
            ListFirmwareImagesResponseResultItemSource,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        version = self.version

        filename = self.filename

        size_bytes = self.size_bytes

        sha256 = self.sha256

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        device_type: dict[str, Any] | None | Unset
        if isinstance(self.device_type, Unset):
            device_type = UNSET
        elif isinstance(
            self.device_type, ListFirmwareImagesResponseResultItemDeviceType
        ):
            device_type = self.device_type.to_dict()
        else:
            device_type = self.device_type

        uploaded_by = self.uploaded_by

        uploaded_at = self.uploaded_at

        source: dict[str, Any] | None | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, ListFirmwareImagesResponseResultItemSource):
            source = self.source.to_dict()
        else:
            source = self.source

        owner: dict[str, Any] | None | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        elif isinstance(self.owner, ListFirmwareImagesResponseResultItemOwner):
            owner = self.owner.to_dict()
        else:
            owner = self.owner

        withdrawn_at: None | str | Unset
        if isinstance(self.withdrawn_at, Unset):
            withdrawn_at = UNSET
        else:
            withdrawn_at = self.withdrawn_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version
        if filename is not UNSET:
            field_dict["filename"] = filename
        if size_bytes is not UNSET:
            field_dict["sizeBytes"] = size_bytes
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type
        if uploaded_by is not UNSET:
            field_dict["uploadedBy"] = uploaded_by
        if uploaded_at is not UNSET:
            field_dict["uploadedAt"] = uploaded_at
        if source is not UNSET:
            field_dict["source"] = source
        if owner is not UNSET:
            field_dict["owner"] = owner
        if withdrawn_at is not UNSET:
            field_dict["withdrawnAt"] = withdrawn_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_firmware_images_response_result_item_device_type import (
            ListFirmwareImagesResponseResultItemDeviceType,  # noqa: PLC0415
        )
        from ..models.list_firmware_images_response_result_item_owner import (
            ListFirmwareImagesResponseResultItemOwner,  # noqa: PLC0415
        )
        from ..models.list_firmware_images_response_result_item_source import (
            ListFirmwareImagesResponseResultItemSource,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        filename = d.pop("filename", UNSET)

        size_bytes = d.pop("sizeBytes", UNSET)

        sha256 = d.pop("sha256", UNSET)

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        def _parse_device_type(
            data: object,
        ) -> ListFirmwareImagesResponseResultItemDeviceType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                device_type_type_0 = (
                    ListFirmwareImagesResponseResultItemDeviceType.from_dict(data)
                )

                return device_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListFirmwareImagesResponseResultItemDeviceType | None | Unset, data
            )

        device_type = _parse_device_type(d.pop("deviceType", UNSET))

        uploaded_by = d.pop("uploadedBy", UNSET)

        uploaded_at = d.pop("uploadedAt", UNSET)

        def _parse_source(
            data: object,
        ) -> ListFirmwareImagesResponseResultItemSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_0 = ListFirmwareImagesResponseResultItemSource.from_dict(
                    data
                )

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListFirmwareImagesResponseResultItemSource | None | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_owner(
            data: object,
        ) -> ListFirmwareImagesResponseResultItemOwner | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                owner_type_0 = ListFirmwareImagesResponseResultItemOwner.from_dict(data)

                return owner_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListFirmwareImagesResponseResultItemOwner | None | Unset, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        def _parse_withdrawn_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        withdrawn_at = _parse_withdrawn_at(d.pop("withdrawnAt", UNSET))

        list_firmware_images_response_result_item = cls(
            id=id,
            name=name,
            version=version,
            filename=filename,
            size_bytes=size_bytes,
            sha256=sha256,
            device_type_id=device_type_id,
            device_type=device_type,
            uploaded_by=uploaded_by,
            uploaded_at=uploaded_at,
            source=source,
            owner=owner,
            withdrawn_at=withdrawn_at,
        )

        list_firmware_images_response_result_item.additional_properties = d
        return list_firmware_images_response_result_item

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

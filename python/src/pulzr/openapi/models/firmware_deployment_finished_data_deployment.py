from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.firmware_deployment_finished_data_deployment_image import (
        FirmwareDeploymentFinishedDataDeploymentImage,
    )


T = TypeVar("T", bound="FirmwareDeploymentFinishedDataDeployment")


@_attrs_define
class FirmwareDeploymentFinishedDataDeployment:
    """
    Attributes:
        id (str):
        name (str):
        application_id (str):
        device_profile_id (str):
        image (FirmwareDeploymentFinishedDataDeploymentImage | None):
    """

    id: str
    name: str
    application_id: str
    device_profile_id: str
    image: FirmwareDeploymentFinishedDataDeploymentImage | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.firmware_deployment_finished_data_deployment_image import (
            FirmwareDeploymentFinishedDataDeploymentImage,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        application_id = self.application_id

        device_profile_id = self.device_profile_id

        image: dict[str, Any] | None
        if isinstance(self.image, FirmwareDeploymentFinishedDataDeploymentImage):
            image = self.image.to_dict()
        else:
            image = self.image

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "applicationId": application_id,
                "deviceProfileId": device_profile_id,
                "image": image,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.firmware_deployment_finished_data_deployment_image import (
            FirmwareDeploymentFinishedDataDeploymentImage,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        application_id = d.pop("applicationId")

        device_profile_id = d.pop("deviceProfileId")

        def _parse_image(
            data: object,
        ) -> FirmwareDeploymentFinishedDataDeploymentImage | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_type_0 = FirmwareDeploymentFinishedDataDeploymentImage.from_dict(
                    data
                )

                return image_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FirmwareDeploymentFinishedDataDeploymentImage | None, data)

        image = _parse_image(d.pop("image"))

        firmware_deployment_finished_data_deployment = cls(
            id=id,
            name=name,
            application_id=application_id,
            device_profile_id=device_profile_id,
            image=image,
        )

        firmware_deployment_finished_data_deployment.additional_properties = d
        return firmware_deployment_finished_data_deployment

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

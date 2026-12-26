from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plan_firmware_deployment_response_device import (
        PlanFirmwareDeploymentResponseDevice,
    )
    from ..models.plan_firmware_deployment_response_device_profile import (
        PlanFirmwareDeploymentResponseDeviceProfile,
    )
    from ..models.plan_firmware_deployment_response_estimate import (
        PlanFirmwareDeploymentResponseEstimate,
    )
    from ..models.plan_firmware_deployment_response_image import (
        PlanFirmwareDeploymentResponseImage,
    )
    from ..models.plan_firmware_deployment_response_params import (
        PlanFirmwareDeploymentResponseParams,
    )


T = TypeVar("T", bound="PlanFirmwareDeploymentResponse")


@_attrs_define
class PlanFirmwareDeploymentResponse:
    """
    Attributes:
        image (PlanFirmwareDeploymentResponseImage | Unset):
        application_id (str | Unset):
        device_profile (PlanFirmwareDeploymentResponseDeviceProfile | Unset):
        devices (list[PlanFirmwareDeploymentResponseDevice] | Unset):
        params (PlanFirmwareDeploymentResponseParams | Unset):
        estimate (None | PlanFirmwareDeploymentResponseEstimate | Unset): Null for a region without a payload table here
            (AS923, AU915).
    """

    image: PlanFirmwareDeploymentResponseImage | Unset = UNSET
    application_id: str | Unset = UNSET
    device_profile: PlanFirmwareDeploymentResponseDeviceProfile | Unset = UNSET
    devices: list[PlanFirmwareDeploymentResponseDevice] | Unset = UNSET
    params: PlanFirmwareDeploymentResponseParams | Unset = UNSET
    estimate: None | PlanFirmwareDeploymentResponseEstimate | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.plan_firmware_deployment_response_estimate import (
            PlanFirmwareDeploymentResponseEstimate,  # noqa: PLC0415
        )

        image: dict[str, Any] | Unset = UNSET
        if not isinstance(self.image, Unset):
            image = self.image.to_dict()

        application_id = self.application_id

        device_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device_profile, Unset):
            device_profile = self.device_profile.to_dict()

        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        estimate: dict[str, Any] | None | Unset
        if isinstance(self.estimate, Unset):
            estimate = UNSET
        elif isinstance(self.estimate, PlanFirmwareDeploymentResponseEstimate):
            estimate = self.estimate.to_dict()
        else:
            estimate = self.estimate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if image is not UNSET:
            field_dict["image"] = image
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if device_profile is not UNSET:
            field_dict["deviceProfile"] = device_profile
        if devices is not UNSET:
            field_dict["devices"] = devices
        if params is not UNSET:
            field_dict["params"] = params
        if estimate is not UNSET:
            field_dict["estimate"] = estimate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_firmware_deployment_response_device import (
            PlanFirmwareDeploymentResponseDevice,  # noqa: PLC0415
        )
        from ..models.plan_firmware_deployment_response_device_profile import (
            PlanFirmwareDeploymentResponseDeviceProfile,  # noqa: PLC0415
        )
        from ..models.plan_firmware_deployment_response_estimate import (
            PlanFirmwareDeploymentResponseEstimate,  # noqa: PLC0415
        )
        from ..models.plan_firmware_deployment_response_image import (
            PlanFirmwareDeploymentResponseImage,  # noqa: PLC0415
        )
        from ..models.plan_firmware_deployment_response_params import (
            PlanFirmwareDeploymentResponseParams,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _image = d.pop("image", UNSET)
        image: PlanFirmwareDeploymentResponseImage | Unset
        if isinstance(_image, Unset):
            image = UNSET
        else:
            image = PlanFirmwareDeploymentResponseImage.from_dict(_image)

        application_id = d.pop("applicationId", UNSET)

        _device_profile = d.pop("deviceProfile", UNSET)
        device_profile: PlanFirmwareDeploymentResponseDeviceProfile | Unset
        if isinstance(_device_profile, Unset):
            device_profile = UNSET
        else:
            device_profile = PlanFirmwareDeploymentResponseDeviceProfile.from_dict(
                _device_profile
            )

        _devices = d.pop("devices", UNSET)
        devices: list[PlanFirmwareDeploymentResponseDevice] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = PlanFirmwareDeploymentResponseDevice.from_dict(
                    devices_item_data
                )

                devices.append(devices_item)

        _params = d.pop("params", UNSET)
        params: PlanFirmwareDeploymentResponseParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = PlanFirmwareDeploymentResponseParams.from_dict(_params)

        def _parse_estimate(
            data: object,
        ) -> None | PlanFirmwareDeploymentResponseEstimate | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                estimate_type_0 = PlanFirmwareDeploymentResponseEstimate.from_dict(data)

                return estimate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlanFirmwareDeploymentResponseEstimate | Unset, data)

        estimate = _parse_estimate(d.pop("estimate", UNSET))

        plan_firmware_deployment_response = cls(
            image=image,
            application_id=application_id,
            device_profile=device_profile,
            devices=devices,
            params=params,
            estimate=estimate,
        )

        plan_firmware_deployment_response.additional_properties = d
        return plan_firmware_deployment_response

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
